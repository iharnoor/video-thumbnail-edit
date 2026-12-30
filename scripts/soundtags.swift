// Labels audio files with the sound classifier built into macOS: one JSON line per file {path, vocal, tags}.
// vocal = share of 3 s windows with singing, rap or speech. music.py compiles and calls this; it runs on the Mac only.
import AVFoundation
import SoundAnalysis

let voices: Set<String> = ["singing", "rapping", "choir_singing", "speech", "humming", "yodeling"]

final class Sink: NSObject, SNResultsObserving {
    var sum: [String: Double] = [:], windows = 0.0, vocal = 0.0
    func request(_ request: SNRequest, didProduce result: SNResult) {
        guard let r = result as? SNClassificationResult else { return }
        windows += 1
        for c in r.classifications where c.confidence > 0.05 { sum[c.identifier, default: 0] += c.confidence }
        if r.classifications.contains(where: { voices.contains($0.identifier) && $0.confidence > 0.35 }) { vocal += 1 }
    }
}

for path in CommandLine.arguments.dropFirst() {
    autoreleasepool {
        guard let analyzer = try? SNAudioFileAnalyzer(url: URL(fileURLWithPath: path)),
              let request = try? SNClassifySoundRequest(classifierIdentifier: .version1) else { return }
        request.windowDuration = CMTime(seconds: 3, preferredTimescale: 1000)
        request.overlapFactor = 0
        let sink = Sink()
        guard (try? analyzer.add(request, withObserver: sink)) != nil else { return }
        analyzer.analyze()
        let n = max(1, sink.windows)
        let tags = sink.sum.filter { $0.value / n > 0.15 }.sorted { $0.value > $1.value }.prefix(8).map(\.key)
        let row: [String: Any] = ["path": path, "vocal": sink.vocal / n, "tags": Array(tags)]
        if let d = try? JSONSerialization.data(withJSONObject: row) { print(String(decoding: d, as: UTF8.self)) }
    }
}
