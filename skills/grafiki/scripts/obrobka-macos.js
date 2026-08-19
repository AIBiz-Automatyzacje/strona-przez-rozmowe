ObjC.import('Foundation');
ObjC.import('AppKit');
ObjC.import('ImageIO');

const TOOL_VERSION = 'obrobka-macos/1.1.0';

function fail(message) {
  throw new Error(message);
}

function unwrapNumber(value, fallback) {
  if (value === undefined || value === null) return fallback;
  const result = Number(ObjC.unwrap(value));
  return Number.isFinite(result) ? result : fallback;
}

function parseArgs(argv) {
  const out = {
    maxLong: 0,
    quality: 78,
    crop: [0, 0, 0, 0], // top, right, bottom, left
    trimAlpha: null,
    canvasSquare: null,
    overwrite: false,
  };
  for (let i = 0; i < argv.length; i++) {
    const key = argv[i];
    if (key === '--overwrite') {
      out.overwrite = true;
      continue;
    }
    if (!key.startsWith('--') || i + 1 >= argv.length) fail(`Nieprawidłowy argument: ${key}`);
    const value = argv[++i];
    if (key === '--input') out.input = value;
    else if (key === '--output') out.output = value;
    else if (key === '--record') out.record = value;
    else if (key === '--source-name') out.sourceName = value;
    else if (key === '--max-long') out.maxLong = Number(value);
    else if (key === '--quality') out.quality = Number(value);
    else if (key === '--crop') out.crop = value.split(',').map(Number);
    else if (key === '--trim-alpha') out.trimAlpha = Number(value);
    else if (key === '--canvas-square') out.canvasSquare = Number(value);
    else fail(`Nieznany argument: ${key}`);
  }
  if (!out.input || !out.output || !out.record) {
    fail('Wymagane: --input, --output i --record');
  }
  if (out.input === out.output) fail('Wejście i wynik muszą być różnymi plikami');
  if (!Number.isInteger(out.maxLong) || out.maxLong < 0) fail('--max-long musi być liczbą całkowitą >= 0');
  if (!Number.isInteger(out.quality) || out.quality < 1 || out.quality > 100) fail('--quality: 1..100');
  if (out.crop.length !== 4 || out.crop.some(v => !Number.isInteger(v) || v < 0)) {
    fail('--crop: cztery nieujemne liczby całkowite góra,prawo,dół,lewo');
  }
  if (out.trimAlpha !== null && (!Number.isInteger(out.trimAlpha) || out.trimAlpha < 0)) {
    fail('--trim-alpha: nieujemny zapas w pikselach');
  }
  if (out.canvasSquare !== null && (!Number.isInteger(out.canvasSquare) || out.canvasSquare < 1)) {
    fail('--canvas-square: dodatni rozmiar płótna w pikselach');
  }
  return out;
}

function sha256(path) {
  const task = $.NSTask.alloc.init;
  const pipe = $.NSPipe.pipe;
  task.launchPath = '/usr/bin/shasum';
  task.arguments = ['-a', '256', path];
  task.standardOutput = pipe;
  task.standardError = pipe;
  task.launch;
  task.waitUntilExit;
  const data = pipe.fileHandleForReading.readDataToEndOfFile;
  const value = ObjC.unwrap($.NSString.alloc.initWithDataEncoding(data, $.NSUTF8StringEncoding));
  if (task.terminationStatus !== 0) fail(`Nie udało się policzyć SHA-256: ${value.trim()}`);
  return value.trim().split(/\s+/)[0];
}

function imageProperties(path) {
  const source = $.CGImageSourceCreateWithURL($.NSURL.fileURLWithPath(path), null);
  if (!source) fail(`Nie można odczytać obrazu: ${path}`);
  const props = $.CGImageSourceCopyPropertiesAtIndex(source, 0, null);
  if (!props) fail(`Nie można odczytać właściwości obrazu: ${path}`);
  const dict = ObjC.castRefToObject(props);
  const raw = ObjC.deepUnwrap(dict);
  return {
    width: Number(raw.PixelWidth || 0),
    height: Number(raw.PixelHeight || 0),
    orientation: Number(raw.Orientation || 1),
    profile: raw.ProfileName || null,
    raw,
  };
}

function forbiddenMetadata(raw) {
  const found = [];
  for (const name of ['{GPS}', '{ExifAux}', '{IPTC}', '{IPTCExt}']) {
    if (raw && raw[name] !== undefined) found.push(name);
  }
  // Enkoder JPEG może odtworzyć wyłącznie techniczne ColorSpace i wymiary.
  // Każde inne pole EXIF jest zabronione.
  const exif = raw && raw['{Exif}'];
  const harmlessExif = new Set(['ColorSpace', 'PixelXDimension', 'PixelYDimension']);
  if (exif) for (const key of Object.keys(exif)) if (!harmlessExif.has(key)) found.push(`{Exif}.${key}`);
  const tiff = raw && raw['{TIFF}'];
  const privateTiff = ['Artist', 'Copyright', 'DateTime', 'DocumentName', 'HostComputer', 'ImageDescription', 'Make', 'Model', 'Software'];
  if (tiff) for (const key of privateTiff) if (tiff[key] !== undefined) found.push(`{TIFF}.${key}`);
  const json = JSON.stringify(raw || {});
  if (/xmp|XML:com\.adobe\.xmp/i.test(json)) found.push('XMP');
  return [...new Set(found)];
}

function bitmapFromNSImage(image, width, height, sourceRect) {
  const target = $.NSBitmapImageRep.alloc.initWithBitmapDataPlanesPixelsWidePixelsHighBitsPerSampleSamplesPerPixelHasAlphaIsPlanarColorSpaceNameBytesPerRowBitsPerPixel(
    null, width, height, 8, 4, true, false, $.NSCalibratedRGBColorSpace, 0, 0
  );
  const context = $.NSGraphicsContext.graphicsContextWithBitmapImageRep(target);
  $.NSGraphicsContext.saveGraphicsState;
  $.NSGraphicsContext.setCurrentContext(context);
  $.NSColor.clearColor.set;
  $.NSRectFillUsingOperation($.NSMakeRect(0, 0, width, height), $.NSCompositingOperationCopy);
  image.drawInRectFromRectOperationFraction(
    $.NSMakeRect(0, 0, width, height),
    sourceRect,
    $.NSCompositingOperationCopy,
    1.0
  );
  $.NSGraphicsContext.restoreGraphicsState;
  const converted = target.bitmapImageRepByConvertingToColorSpaceRenderingIntent(
    $.NSColorSpace.sRGBColorSpace,
    $.NSColorRenderingIntentPerceptual
  );
  return converted || target.bitmapImageRepByRetaggingWithColorSpace($.NSColorSpace.sRGBColorSpace);
}

function imageFromRep(rep, width, height) {
  const image = $.NSImage.alloc.initWithSize($.NSMakeSize(width, height));
  image.addRepresentation(rep);
  return image;
}

function bitmapOnSquare(rep, width, height, size) {
  if (Math.max(width, height) > size) fail('--canvas-square jest mniejsze od treści po skalowaniu');
  const target = $.NSBitmapImageRep.alloc.initWithBitmapDataPlanesPixelsWidePixelsHighBitsPerSampleSamplesPerPixelHasAlphaIsPlanarColorSpaceNameBytesPerRowBitsPerPixel(
    null, size, size, 8, 4, true, false, $.NSCalibratedRGBColorSpace, 0, 0
  );
  const context = $.NSGraphicsContext.graphicsContextWithBitmapImageRep(target);
  $.NSGraphicsContext.saveGraphicsState;
  $.NSGraphicsContext.setCurrentContext(context);
  $.NSColor.clearColor.set;
  $.NSRectFillUsingOperation($.NSMakeRect(0, 0, size, size), $.NSCompositingOperationCopy);
  const image = imageFromRep(rep, width, height);
  image.drawInRectFromRectOperationFraction(
    $.NSMakeRect(Math.floor((size - width) / 2), Math.floor((size - height) / 2), width, height),
    $.NSZeroRect,
    $.NSCompositingOperationCopy,
    1.0
  );
  $.NSGraphicsContext.restoreGraphicsState;
  const converted = target.bitmapImageRepByConvertingToColorSpaceRenderingIntent(
    $.NSColorSpace.sRGBColorSpace,
    $.NSColorRenderingIntentPerceptual
  );
  return converted || target.bitmapImageRepByRetaggingWithColorSpace($.NSColorSpace.sRGBColorSpace);
}

function exactAlphaBounds(rep, width, height, threshold) {
  const cg = rep.CGImage;
  const bitsPerPixel = Number($.CGImageGetBitsPerPixel(cg));
  const samples = bitsPerPixel / 8;
  const rowBytes = Number($.CGImageGetBytesPerRow(cg));
  const alphaInfo = Number($.CGImageGetAlphaInfo(cg));
  if (!Number.isInteger(samples) || samples < 2 || ![1, 2, 3, 4].includes(alphaInfo)) {
    fail(`Obraz nie ma obsługiwanego kanału alfa: bitsPerPixel=${bitsPerPixel}, alphaInfo=${alphaInfo}`);
  }
  const alphaOffset = [2, 4].includes(alphaInfo) ? 0 : samples - 1;
  const data = ObjC.castRefToObject($.CGDataProviderCopyData($.CGImageGetDataProvider(cg)));
  const encoded = ObjC.unwrap(data.base64EncodedStringWithOptions(0));
  const decode = new Int16Array(128);
  decode.fill(-1);
  const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  for (let i = 0; i < alphabet.length; i++) decode[alphabet.charCodeAt(i)] = i;
  const alphaLimit = Math.floor(threshold * 255);
  let minX = width, minY = height, maxX = -1, maxY = -1;
  let byteIndex = 0;
  function inspect(value) {
    const inRow = byteIndex % rowBytes;
    if (inRow < width * samples && inRow % samples === alphaOffset && value > alphaLimit) {
      const x = Math.floor(inRow / samples);
      const y = Math.floor(byteIndex / rowBytes);
      if (x < minX) minX = x;
      if (x > maxX) maxX = x;
      if (y < minY) minY = y;
      if (y > maxY) maxY = y;
    }
    byteIndex++;
  }
  for (let i = 0; i < encoded.length; i += 4) {
    const a = decode[encoded.charCodeAt(i)], b = decode[encoded.charCodeAt(i + 1)];
    const cChar = encoded.charCodeAt(i + 2), dChar = encoded.charCodeAt(i + 3);
    const c = cChar === 61 ? 0 : decode[cChar], d = dChar === 61 ? 0 : decode[dChar];
    inspect((a << 2) | (b >> 4));
    if (cChar !== 61) inspect(((b & 15) << 4) | (c >> 2));
    if (dChar !== 61) inspect(((c & 3) << 6) | d);
  }
  if (maxX < 0) fail('Nie znaleziono nieprzezroczystych pikseli');
  return {minX, minY, maxX, maxY};
}

function writeJsonAtomic(path, value) {
  const parent = ObjC.unwrap($(path).stringByDeletingLastPathComponent);
  const fm = $.NSFileManager.defaultManager;
  if (!fm.fileExistsAtPath(parent)) fail(`Brak katalogu dla rekordu audytu: ${parent}`);
  const json = JSON.stringify(value, null, 2) + '\n';
  const ok = $(json).writeToFileAtomicallyEncodingError(path, true, $.NSUTF8StringEncoding, null);
  if (!ok) fail(`Nie udało się zapisać rekordu audytu: ${path}`);
}

function run(argv) {
  const args = parseArgs(argv);
  const fm = $.NSFileManager.defaultManager;
  if (!fm.fileExistsAtPath(args.input)) fail(`Brak wejścia: ${args.input}`);
  const canonicalInput = ObjC.unwrap($(args.input).stringByStandardizingPath.stringByResolvingSymlinksInPath);
  const canonicalOutput = ObjC.unwrap($(args.output).stringByStandardizingPath.stringByResolvingSymlinksInPath);
  if (canonicalInput === canonicalOutput) fail('Wejście i wynik wskazują ten sam plik');
  if (fm.fileExistsAtPath(args.output) && !args.overwrite) fail(`Wynik już istnieje (użyj --overwrite świadomie): ${args.output}`);
  if (fm.fileExistsAtPath(args.record) && !args.overwrite) fail(`Rekord już istnieje (użyj --overwrite świadomie): ${args.record}`);

  const ext = ObjC.unwrap($(args.output).pathExtension).toLowerCase();
  if (!['jpg', 'jpeg', 'png'].includes(ext)) fail('Wynik musi być prawdziwym JPEG albo PNG');

  const props = imageProperties(args.input);
  const sourceImage = $.NSImage.alloc.initWithContentsOfFile(args.input);
  if (!sourceImage) fail(`AppKit nie może otworzyć: ${args.input}`);
  let width = [5, 6, 7, 8].includes(props.orientation) ? props.height : props.width;
  let height = [5, 6, 7, 8].includes(props.orientation) ? props.width : props.height;
  if (!(width > 0 && height > 0)) fail('Obraz ma zerowe wymiary');
  // Rysowanie NSImage do świeżego bufora stosuje orientację EXIF, a nowy
  // bufor nie niesie tagu orientacji ani metadanych wejściowych.
  let workingRep = bitmapFromNSImage(sourceImage, width, height, $.NSZeroRect);
  let workingImage = imageFromRep(workingRep, width, height);
  const operations = [];
  if (props.orientation !== 1) operations.push(`normalizacja orientacji EXIF ${props.orientation}→1`);

  let [top, right, bottom, left] = args.crop;
  if (args.trimAlpha !== null) {
    const bounds = exactAlphaBounds(workingRep, width, height, 0.02);
    left = Math.max(left, Math.max(0, bounds.minX - args.trimAlpha));
    right = Math.max(right, Math.max(0, width - 1 - bounds.maxX - args.trimAlpha));
    // CGImage zwraca rzędy od góry, zaś NSImage sourceRect używa początku
    // od dołu. Przeliczamy tylko oś Y; nazwy w audycie pozostają ludzkie.
    top = Math.max(top, Math.max(0, bounds.minY - args.trimAlpha));
    bottom = Math.max(bottom, Math.max(0, height - 1 - bounds.maxY - args.trimAlpha));
    operations.push(`przycięcie marginesów (zapas ${args.trimAlpha} px)`);
  }
  if (top + bottom >= height || left + right >= width) fail('Kadr usuwa cały obraz');
  if ([top, right, bottom, left].some(v => v > 0)) {
    const croppedWidth = width - left - right;
    const croppedHeight = height - top - bottom;
    operations.push(`kadr brzegów: ${top}/${bottom}/${left}/${right} px`);
    width = croppedWidth;
    height = croppedHeight;
  }

  const beforeScaleLong = Math.max(width, height);
  let outputWidth = width, outputHeight = height;
  if (args.maxLong > 0 && beforeScaleLong > args.maxLong) {
    const scale = args.maxLong / beforeScaleLong;
    outputWidth = Math.max(1, Math.round(width * scale));
    outputHeight = Math.max(1, Math.round(height * scale));
    operations.push(`skalowanie ${beforeScaleLong}→${Math.max(outputWidth, outputHeight)}`);
  }
  const sourceRect = $.NSMakeRect(left, bottom, width, height);
  const rendered = bitmapFromNSImage(workingImage, outputWidth, outputHeight, sourceRect);
  const contentWidth = outputWidth;
  const contentHeight = outputHeight;
  let finalRep = rendered;
  width = contentWidth;
  height = contentHeight;
  if (args.canvasSquare !== null) {
    if (ext !== 'png') fail('--canvas-square jest dozwolone tylko dla PNG');
    finalRep = bitmapOnSquare(rendered, contentWidth, contentHeight, args.canvasSquare);
    width = args.canvasSquare;
    height = args.canvasSquare;
    operations.push(`osadzenie na przezroczystym płótnie ${width}×${height}`);
  }

  const parent = ObjC.unwrap($(args.output).stringByDeletingLastPathComponent);
  if (!fm.fileExistsAtPath(parent)) fail(`Brak katalogu wyniku: ${parent}`);
  const encodeProps = ext === 'png'
    ? $.NSDictionary.dictionary
    : $.NSDictionary.dictionaryWithObjectForKey($(args.quality / 100), $.NSImageCompressionFactor);
  const imageType = ext === 'png' ? $.NSBitmapImageFileTypePNG : $.NSBitmapImageFileTypeJPEG;
  const data = finalRep.representationUsingTypeProperties(imageType, encodeProps);
  // Zapis atomowy tworzy plik tymczasowy w tym samym katalogu i dopiero
  // potem podmienia wynik. Źródło nie jest nigdy modyfikowane.
  if (!data || !data.writeToFileAtomically(args.output, true)) fail('Enkoder nie zapisał wyniku');

  const outputProps = imageProperties(args.output);
  const forbidden = forbiddenMetadata(outputProps.raw);
  if (forbidden.length) fail(`Wynik zawiera prywatne metadane: ${forbidden.join(', ')}`);
  if (outputProps.orientation !== 1) fail(`Wynik ma orientację EXIF ${outputProps.orientation}, oczekiwano 1`);
  if (!outputProps.profile || !/sRGB/i.test(outputProps.profile)) fail(`Wynik nie ma profilu sRGB: ${outputProps.profile || 'brak'}`);
  if (outputProps.width !== width || outputProps.height !== height) {
    fail(`Wynik ma ${outputProps.width}x${outputProps.height}, oczekiwano ${width}x${height}`);
  }
  if (ext === 'png' && !outputProps.raw['{PNG}']) fail('Rozszerzenie .png nie zgadza się z zawartością');
  if (ext !== 'png' && !outputProps.raw['{JFIF}']) fail('Rozszerzenie JPEG nie zgadza się z zawartością');
  const actualFormat = ext === 'png' ? 'png' : 'jpeg';
  operations.push(ext === 'png' ? 'konwersja do png' : `konwersja do jpg q${args.quality}`);
  operations.push('konwersja profilu do sRGB');
  operations.push('metadane prywatne usunięte');

  const record = {
    schema: 1,
    tool: TOOL_VERSION,
    sourceName: args.sourceName || ObjC.unwrap($(args.input).lastPathComponent),
    input: {
      path: args.input,
      sha256: sha256(args.input),
      width: props.width,
      height: props.height,
      orientation: props.orientation,
    },
    output: {
      path: args.output,
      sha256: sha256(args.output),
      format: actualFormat,
      width,
      height,
    },
    parameters: {
      crop: {top, right, bottom, left},
      maxLong: args.maxLong,
      quality: ext === 'png' ? null : args.quality,
      trimAlphaPadding: args.trimAlpha,
      canvasSquare: args.canvasSquare,
      allowUpscale: false,
      outputColorSpace: 'sRGB',
    },
    operations,
    verification: {
      forbiddenMetadata: [],
      orientation: 1,
      renderedContentWidth: contentWidth,
      renderedContentHeight: contentHeight,
      noUpscale: Math.max(contentWidth, contentHeight) <= Math.max(props.width, props.height),
    },
  };
  writeJsonAtomic(args.record, record);
  return JSON.stringify(record);
}
