ObjC.import('Foundation');
ObjC.import('AppKit');
ObjC.import('ImageIO');

function alphaStats(source) {
  const image = $.CGImageSourceCreateImageAtIndex(source, 0, null);
  if (!image) throw new Error('Nie można zdekodować pikseli obrazu');
  const bitsPerPixel = Number($.CGImageGetBitsPerPixel(image));
  const samples = bitsPerPixel / 8;
  const rowBytes = Number($.CGImageGetBytesPerRow(image));
  const width = Number($.CGImageGetWidth(image));
  const alphaInfo = Number($.CGImageGetAlphaInfo(image));
  if (!Number.isInteger(samples) || samples < 2 || ![1, 2, 3, 4].includes(alphaInfo)) {
    return {hasAlphaChannel: false, hasTransparentPixel: false, hasVisiblePixel: true, realAlpha: false};
  }
  const alphaOffset = [2, 4].includes(alphaInfo) ? 0 : samples - 1;
  const data = ObjC.castRefToObject($.CGDataProviderCopyData($.CGImageGetDataProvider(image)));
  const encoded = ObjC.unwrap(data.base64EncodedStringWithOptions(0));
  const decode = new Int16Array(128);
  decode.fill(-1);
  const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  for (let i = 0; i < alphabet.length; i++) decode[alphabet.charCodeAt(i)] = i;
  let minAlpha = 255, maxAlpha = 0, byteIndex = 0;
  function inspectByte(value) {
    const inRow = byteIndex % rowBytes;
    if (inRow < width * samples && inRow % samples === alphaOffset) {
      minAlpha = Math.min(minAlpha, value);
      maxAlpha = Math.max(maxAlpha, value);
    }
    byteIndex++;
  }
  for (let i = 0; i < encoded.length; i += 4) {
    const a = decode[encoded.charCodeAt(i)], b = decode[encoded.charCodeAt(i + 1)];
    const cChar = encoded.charCodeAt(i + 2), dChar = encoded.charCodeAt(i + 3);
    const c = cChar === 61 ? 0 : decode[cChar], d = dChar === 61 ? 0 : decode[dChar];
    inspectByte((a << 2) | (b >> 4));
    if (cChar !== 61) inspectByte(((b & 15) << 4) | (c >> 2));
    if (dChar !== 61) inspectByte(((c & 3) << 6) | d);
  }
  const hasTransparentPixel = minAlpha < 255;
  const hasVisiblePixel = maxAlpha > 0;
  return {
    hasAlphaChannel: true,
    hasTransparentPixel,
    hasVisiblePixel,
    realAlpha: hasTransparentPixel && hasVisiblePixel,
  };
}

function inspect(path) {
  const source = $.CGImageSourceCreateWithURL($.NSURL.fileURLWithPath(path), null);
  if (!source) throw new Error(`Nie można odczytać obrazu: ${path}`);
  const ref = $.CGImageSourceCopyPropertiesAtIndex(source, 0, null);
  if (!ref) throw new Error(`Brak właściwości obrazu: ${path}`);
  const raw = ObjC.deepUnwrap(ObjC.castRefToObject(ref));
  const privateKeys = [];
  for (const name of ['{GPS}', '{ExifAux}', '{IPTC}', '{IPTCExt}']) {
    if (raw[name] !== undefined) privateKeys.push(name);
  }
  const harmlessExif = new Set(['ColorSpace', 'PixelXDimension', 'PixelYDimension']);
  if (raw['{Exif}']) for (const key of Object.keys(raw['{Exif}'])) {
    if (!harmlessExif.has(key)) privateKeys.push(`{Exif}.${key}`);
  }
  const privateTiff = new Set(['Artist', 'Copyright', 'DateTime', 'DocumentName', 'HostComputer', 'ImageDescription', 'Make', 'Model', 'Software']);
  if (raw['{TIFF}']) for (const key of Object.keys(raw['{TIFF}'])) {
    if (privateTiff.has(key)) privateKeys.push(`{TIFF}.${key}`);
  }
  if (/xmp|XML:com\.adobe\.xmp/i.test(JSON.stringify(raw))) privateKeys.push('XMP');
  const alpha = alphaStats(source);
  return {
    path,
    width: Number(raw.PixelWidth || 0),
    height: Number(raw.PixelHeight || 0),
    orientation: Number(raw.Orientation || 1),
    profile: raw.ProfileName || null,
    dictionaries: Object.keys(raw).filter(key => /^\{.*\}$/.test(key)).sort(),
    privateKeys: [...new Set(privateKeys)],
    clean: privateKeys.length === 0,
    ...alpha,
  };
}

function run(argv) {
  if (!argv[0]) throw new Error('Użycie: plik [--require-clean] [--require-alpha]');
  const result = inspect(argv[0]);
  if (argv.includes('--require-clean') && !result.clean) {
    throw new Error(`Prywatne metadane: ${result.privateKeys.join(', ')}`);
  }
  if (argv.includes('--require-alpha') && !result.realAlpha) {
    throw new Error('Obraz nie ma jednocześnie widocznych i przezroczystych pikseli');
  }
  return JSON.stringify(result);
}
