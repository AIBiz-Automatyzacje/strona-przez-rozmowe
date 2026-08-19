// Kontrola wyniku wideo bez ffmpeg — macOS, AVFoundation przez JXA.
// Użycie:
//   osascript -l JavaScript sprawdz-wideo-macos.js <plik.mp4> [--frames <katalog>] [--count 3]
//     [--require-silent] [--max-bytes 3000000]
// Wypisuje JSON (ostatnia linia stdout) z: width, height, aspect, durationSeconds,
// frameRate, hasAudio, sizeBytes, sha256 (przez wbudowane /usr/bin/shasum), magic bytes;
// z --frames zapisuje klatki (start, środek, koniec, ...) jako PNG do oglądu (Read),
// oraz loopDelta = średnia różnica pikseli pierwszej i ostatniej klatki (0..255;
// im mniej, tym płynniejsza pętla) i frames = ścieżki zapisanych klatek.
// Nic nie modyfikuje w pliku wejściowym. Sukces: JSON na stdout, kod 0. Naruszenie
// --require-silent / --max-bytes / magic bytes albo błąd odczytu: jak w sprawdz-metadane-macos.js —
// wyjątek ("execution error: …", w treści lista problemów i JSON), kod 1.
ObjC.import('Foundation');
ObjC.import('AppKit');
ObjC.import('CoreGraphics');
ObjC.import('AVFoundation');
ObjC.import('CoreMedia');
// Mostek JXA nie wystawia klas AVFoundation przez `$.` — ładujemy framework
// i pobieramy klasy po nazwie (zmierzone na macOS 15/26, 17.08.2026).
$.NSBundle.bundleWithPath('/System/Library/Frameworks/AVFoundation.framework').load;
const AVURLAsset = $.NSClassFromString('AVURLAsset');
const AVAssetImageGenerator = $.NSClassFromString('AVAssetImageGenerator');

function parseArgs(argv) {
  const opts = {path: null, frames: null, count: 3, requireSilent: false, maxBytes: null};
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === '--frames') opts.frames = argv[++i];
    else if (arg === '--count') opts.count = Math.max(2, parseInt(argv[++i], 10) || 3);
    else if (arg === '--require-silent') opts.requireSilent = true;
    else if (arg === '--max-bytes') opts.maxBytes = parseInt(argv[++i], 10);
    else if (arg.startsWith('--')) throw new Error(`Nieznany parametr: ${arg}`);
    else if (!opts.path) opts.path = arg;
    else throw new Error(`Nadmiarowy argument: ${arg}`);
  }
  if (!opts.path) throw new Error('Podaj ścieżkę do pliku wideo');
  return opts;
}

function absolute(path) {
  const cwd = ObjC.unwrap($.NSFileManager.defaultManager.currentDirectoryPath);
  return path.startsWith('/') ? path : `${cwd}/${path}`;
}

function shell(command) {
  const task = $.NSTask.alloc.init;
  task.launchPath = '/bin/sh';
  task.arguments = ['-c', command];
  const pipe = $.NSPipe.pipe;
  task.standardOutput = pipe;
  task.launch;
  task.waitUntilExit;
  const data = pipe.fileHandleForReading.readDataToEndOfFile;
  return ObjC.unwrap($.NSString.alloc.initWithDataEncoding(data, $.NSUTF8StringEncoding)) || '';
}

function magicIsMp4(path) {
  const handle = $.NSFileHandle.fileHandleForReadingAtPath(path);
  if (handle.isNil()) return false;
  const data = handle.readDataOfLength(12);
  handle.closeFile;
  const bytes = ObjC.unwrap(data.base64EncodedStringWithOptions(0));
  const decoded = ObjC.unwrap($.NSString.alloc.initWithDataEncoding(
    $.NSData.alloc.initWithBase64EncodedStringOptions(bytes, 0), $.NSISOLatin1StringEncoding)) || '';
  return decoded.length >= 12 && decoded.substr(4, 4) === 'ftyp';
}

function seconds(cmTime) {
  return Number($.CMTimeGetSeconds(cmTime));
}

function pixels(cgImage) {
  // Piksele przez CGDataProvider (ta sama droga co w sprawdz-metadane-macos.js);
  // NSBitmapImageRep.bitmapData jako wskaźnik nie przechodzi przez mostek JXA.
  const rep = $.NSBitmapImageRep.alloc.initWithCGImage(cgImage);
  const width = Number($.CGImageGetWidth(cgImage)), height = Number($.CGImageGetHeight(cgImage));
  const samples = Number($.CGImageGetBitsPerPixel(cgImage)) / 8;
  const rowBytes = Number($.CGImageGetBytesPerRow(cgImage));
  const data = ObjC.castRefToObject($.CGDataProviderCopyData($.CGImageGetDataProvider(cgImage)));
  const encoded = ObjC.unwrap(data.base64EncodedStringWithOptions(0));
  const decode = new Int16Array(128);
  decode.fill(-1);
  const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
  for (let i = 0; i < alphabet.length; i++) decode[alphabet.charCodeAt(i)] = i;
  const out = new Uint8Array(rowBytes * height + 3);
  let index = 0;
  for (let i = 0; i < encoded.length; i += 4) {
    const a = decode[encoded.charCodeAt(i)], b = decode[encoded.charCodeAt(i + 1)];
    const cChar = encoded.charCodeAt(i + 2), dChar = encoded.charCodeAt(i + 3);
    const c = cChar === 61 ? 0 : decode[cChar], d = dChar === 61 ? 0 : decode[dChar];
    out[index++] = (a << 2) | (b >> 4);
    if (cChar !== 61) out[index++] = ((b & 15) << 4) | (c >> 2);
    if (dChar !== 61) out[index++] = ((c & 3) << 6) | d;
  }
  return {rep, width, height, samples, rowBytes, data: out};
}

function meanDifference(first, last) {
  if (first.width !== last.width || first.height !== last.height) return null;
  const channels = Math.min(first.samples, last.samples, 3);
  let total = 0, count = 0;
  const step = Math.max(1, Math.floor(first.width / 400));
  for (let y = 0; y < first.height; y += step) {
    for (let x = 0; x < first.width; x += step) {
      for (let c = 0; c < channels; c++) {
        total += Math.abs(first.data[y * first.rowBytes + x * first.samples + c] - last.data[y * last.rowBytes + x * last.samples + c]);
        count++;
      }
    }
  }
  return count ? Math.round((total / count) * 100) / 100 : null;
}

function writePng(rep, path) {
  const png = rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG, $());
  if (!png.writeToFileAtomically(path, true)) throw new Error(`Nie można zapisać klatki: ${path}`);
}

function inspect(opts) {
  const path = absolute(opts.path);
  const fm = $.NSFileManager.defaultManager;
  if (!fm.fileExistsAtPath(path)) throw new Error(`Nie znaleziono pliku: ${path}`);
  const attributes = fm.attributesOfItemAtPathError(path, null);
  const sizeBytes = Number(ObjC.unwrap(attributes.valueForKey('NSFileSize')));
  const asset = AVURLAsset.alloc.initWithURLOptions($.NSURL.fileURLWithPath(path), $());
  const durationSeconds = seconds(asset.duration);
  const videoTracks = asset.tracksWithMediaType('vide');
  const audioTracks = asset.tracksWithMediaType('soun');
  if (Number(videoTracks.count) === 0) throw new Error('Plik nie ma ścieżki wideo albo nie da się go zdekodować');
  const track = videoTracks.objectAtIndex(0);
  const size = track.naturalSize;
  const transform = track.preferredTransform;
  const rotated = Math.abs(Number(transform.a)) < 0.5 && Math.abs(Number(transform.b)) > 0.5;
  const width = Math.round(Number(rotated ? size.height : size.width));
  const height = Math.round(Number(rotated ? size.width : size.height));
  const frameRate = Math.round(Number(track.nominalFrameRate) * 100) / 100;
  const result = {
    path,
    magicMp4: magicIsMp4(path),
    width,
    height,
    aspect: height ? Math.round((width / height) * 1000) / 1000 : null,
    durationSeconds: Math.round(durationSeconds * 1000) / 1000,
    frameRate,
    hasAudio: Number(audioTracks.count) > 0,
    sizeBytes,
    sha256: shell(`/usr/bin/shasum -a 256 "${path.replace(/"/g, '\\"')}" | cut -d' ' -f1`).trim(),
    frames: [],
    loopDelta: null,
    problems: [],
  };
  if (opts.frames) {
    const dir = absolute(opts.frames);
    fm.createDirectoryAtPathWithIntermediateDirectoriesAttributesError(dir, true, $(), null);
    const generator = AVAssetImageGenerator.alloc.initWithAsset(asset);
    generator.appliesPreferredTrackTransform = true;
    generator.requestedTimeToleranceBefore = $.kCMTimeZero;
    generator.requestedTimeToleranceAfter = $.kCMTimeZero;
    const stem = ObjC.unwrap($.NSString.stringWithString(path).lastPathComponent.stringByDeletingPathExtension);
    const frameStep = frameRate > 0 ? 1 / frameRate : 0.04;
    const times = [];
    for (let i = 0; i < opts.count; i++) {
      let t = (durationSeconds * i) / (opts.count - 1);
      if (i === opts.count - 1) t = Math.max(0, durationSeconds - frameStep); // ostatnia zdekodowana klatka
      times.push(t);
    }
    let first = null, last = null;
    times.forEach((t, i) => {
      const cg = generator.copyCGImageAtTimeActualTimeError($.CMTimeMakeWithSeconds(t, 600), null, null);
      if (!cg) throw new Error(`Nie można zdekodować klatki w ${t.toFixed(2)} s`);
      const frame = pixels(cg);
      const target = `${dir}/${stem}-klatka-${i + 1}-${t.toFixed(2)}s.png`;
      writePng(frame.rep, target);
      result.frames.push(target);
      if (i === 0) first = frame;
      if (i === times.length - 1) last = frame;
    });
    if (first && last) result.loopDelta = meanDifference(first, last);
  }
  if (!result.magicMp4) result.problems.push('magic bytes nie są MP4 (ftyp)');
  if (opts.requireSilent && result.hasAudio) result.problems.push('plik ma ścieżkę dźwiękową');
  if (opts.maxBytes && sizeBytes > opts.maxBytes) result.problems.push(`waga ${sizeBytes} B przekracza ${opts.maxBytes} B`);
  return result;
}

function run(argv) {
  const result = inspect(parseArgs(argv));
  if (result.problems.length) {
    throw new Error(`${result.problems.join('; ')} | ${JSON.stringify(result)}`);
  }
  return JSON.stringify(result);
}
