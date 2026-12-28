// Draws the README and release images into docs/: hero, check, how-it-works, and social-preview
// (the hero at 1x, under the 1 MB GitHub accepts in Settings → Social preview).
// Colours and verdict chips follow Benthic's own design (benthic/static/tokens.css, the social cards).
// The references are the public demo list from benthic.isoglu.com; nothing comes from anyone's own files.
// Usage, from the repo root: swift docs/visuals.swift
// With a folder it writes the frames of docs/check.webp there instead, 20 a second:
//   swift docs/visuals.swift <folder> && img2webp -loop 0 -lossy -q 80 -d 50 <folder>/*.png -d 4000 <folder>/111.png -o docs/check.webp
import AppKit

func rgb(_ hex: UInt32, _ alpha: CGFloat = 1) -> NSColor {
    NSColor(srgbRed: CGFloat(hex >> 16 & 255) / 255, green: CGFloat(hex >> 8 & 255) / 255, blue: CGFloat(hex & 255) / 255, alpha: alpha)
}
let ink = rgb(0xeaf2ff), muted = rgb(0x9aabc6), cyan = rgb(0x5cd3f2), deep = rgb(0x040a17), line = rgb(0xa0beff, 0.14)

// Every image is drawn at 2x (unless asked otherwise) in sRGB with a top-left origin.
let frames = CommandLine.arguments.dropFirst().first
func png(_ name: String, _ w: CGFloat, _ h: CGFloat, scale: CGFloat = 2, _ draw: () -> Void) {
    if frames != nil, !name.hasPrefix("/") { return }
    let cg = CGContext(data: nil, width: Int(w * scale), height: Int(h * scale), bitsPerComponent: 8, bytesPerRow: 0,
                       space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
    cg.scaleBy(x: scale, y: -scale)
    cg.translateBy(x: 0, y: -h)
    NSGraphicsContext.current = NSGraphicsContext(cgContext: cg, flipped: true)
    draw()
    NSGraphicsContext.current = nil
    let rep = NSBitmapImageRep(cgImage: cg.makeImage()!)
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: name.hasPrefix("/") ? name + ".png" : "docs/\(name).png"))
}

func attributed(_ s: String, _ size: CGFloat, _ weight: NSFont.Weight, _ color: NSColor, kern: CGFloat = 0) -> NSAttributedString {
    NSAttributedString(string: s, attributes: [.font: NSFont.systemFont(ofSize: size, weight: weight), .foregroundColor: color, .kern: kern])
}

@discardableResult
func text(_ s: String, _ x: CGFloat, _ y: CGFloat, _ size: CGFloat, _ weight: NSFont.Weight = .regular, _ color: NSColor = ink, kern: CGFloat = 0) -> CGFloat {
    let a = attributed(s, size, weight, color, kern: kern)
    a.draw(at: NSPoint(x: x, y: y))
    return a.size().width
}

func wrapped(_ s: String, _ r: NSRect, _ size: CGFloat, _ weight: NSFont.Weight = .regular, _ color: NSColor = ink, center: Bool = false) {
    let style = NSMutableParagraphStyle()
    style.lineSpacing = 3
    if center { style.alignment = .center }
    NSAttributedString(string: s, attributes: [.font: NSFont.systemFont(ofSize: size, weight: weight), .foregroundColor: color, .paragraphStyle: style])
        .draw(with: r, options: [.usesLineFragmentOrigin, .usesFontLeading])
}

// The brand's headline: white fading to pale blue from 35 % down, as on the social cards.
func headline(_ s: String, _ x: CGFloat, _ y: CGFloat, _ size: CGFloat, _ weight: NSFont.Weight = .semibold, kern: CGFloat) {
    let a = attributed(s, size, weight, .white, kern: kern)
    let sz = a.size()
    NSImage(size: sz, flipped: true) { r in
        a.draw(at: .zero)
        NSGraphicsContext.current!.compositingOperation = .sourceIn
        NSGradient(colors: [.white, .white, rgb(0xa6d9ff)], atLocations: [0, 0.35, 1], colorSpace: .sRGB)!.draw(in: r, angle: 90)
        return true
    }.draw(in: NSRect(origin: NSPoint(x: x, y: y), size: sz), from: .zero, operation: .sourceOver, fraction: 1, respectFlipped: true, hints: nil)
}

func symbol(_ name: String, _ cx: CGFloat, _ cy: CGFloat, _ size: CGFloat, _ color: NSColor, _ weight: NSFont.Weight = .semibold) {
    let config = NSImage.SymbolConfiguration(pointSize: size, weight: weight).applying(.init(paletteColors: [color]))
    let img = NSImage(systemSymbolName: name, accessibilityDescription: nil)!.withSymbolConfiguration(config)!
    let s = img.size
    img.draw(in: NSRect(x: cx - s.width / 2, y: cy - s.height / 2, width: s.width, height: s.height),
             from: .zero, operation: .sourceOver, fraction: 1, respectFlipped: true, hints: nil)
}

// A soft elliptical glow, transparent from 70 % of its radius, like the cards' radial-gradient().
func glow(_ cx: CGFloat, _ cy: CGFloat, _ rx: CGFloat, _ ry: CGFloat, _ color: NSColor) {
    let cg = NSGraphicsContext.current!.cgContext
    cg.saveGState()
    cg.translateBy(x: cx, y: cy)
    cg.scaleBy(x: rx, y: ry)
    let g = CGGradient(colorsSpace: CGColorSpace(name: CGColorSpace.sRGB), colors: [color.cgColor, color.withAlphaComponent(0).cgColor] as CFArray, locations: [0, 0.7])!
    cg.drawRadialGradient(g, startCenter: .zero, startRadius: 0, endCenter: .zero, endRadius: 1, options: [])
    cg.restoreGState()
}

// Benthic's deep-water background: navy with a blue glow top left, violet top right and cyan from below.
func water(_ r: NSRect, _ radius: CGFloat) {
    NSGraphicsContext.saveGraphicsState()
    NSBezierPath(roundedRect: r, xRadius: radius, yRadius: radius).addClip()
    deep.setFill()
    r.fill()
    glow(r.minX + r.width * 0.06, r.minY - r.height * 0.14, 660, 520, rgb(0x0f6cd8, 0.62))
    glow(r.minX + r.width * 0.96, r.minY - r.height * 0.10, 600, 500, rgb(0x6a4cff, 0.40))
    glow(r.midX, r.maxY + r.height * 0.28, 880, 480, rgb(0x0096d6, 0.28))
    NSGraphicsContext.restoreGraphicsState()
}

// Isobaths as in the app icon: scaled copies of one wobbly ring, so no two ever cross. Every fifth is heavier.
func isobaths(_ cx: CGFloat, _ cy: CGFloat, from r0: CGFloat, to r1: CGFloat, step: CGFloat, alpha: CGFloat) {
    var i = 0
    for r in stride(from: r0, through: r1, by: step) {
        let p = NSBezierPath()
        for k in 0...240 {
            let t = CGFloat(k) / 240 * 2 * .pi
            let f = 1 + 0.07 * sin(2 * t + 0.6) + 0.045 * sin(3 * t + 2.1) + 0.02 * sin(5 * t + 0.3)
            let pt = NSPoint(x: cx + r * 1.18 * f * cos(t), y: cy + r * f * sin(t))
            k == 0 ? p.move(to: pt) : p.line(to: pt)
        }
        p.lineWidth = i % 5 == 0 ? 1.6 : 1
        cyan.withAlphaComponent(i % 5 == 0 ? alpha * 1.8 : alpha).setStroke()
        p.stroke()
        i += 1
    }
}

func panel(_ r: NSRect, _ radius: CGFloat = 18) {
    let p = NSBezierPath(roundedRect: r, xRadius: radius, yRadius: radius)
    NSGradient(colors: [rgb(0xffffff, 0.065), rgb(0xffffff, 0.02)])!.draw(in: p, angle: 90)
    line.setStroke()
    p.lineWidth = 1
    p.stroke()
}

// Verdict chips, as in the app and on the cards: symbol, colour, filled or outlined.
enum Verdict: String { case verified = "Verified", doi = "DOI corrected", notFound = "Not found", retracted = "Retracted", mismatch = "Mismatch" }
func chip(_ v: Verdict, _ x: CGFloat, _ y: CGFloat, width: CGFloat) {
    let (sym, fg, fill, stroke): (String, NSColor, NSColor?, NSColor?) = switch v {
    case .verified: ("checkmark.circle", rgb(0x5fe0ee), rgb(0x45d3e6, 0.14), nil)
    case .doi: ("pencil", rgb(0x5fe0ee), nil, rgb(0x5fe0ee, 0.6))
    case .notFound: ("xmark.circle", rgb(0xff9b92), rgb(0xff8e84, 0.15), nil)
    case .retracted: ("nosign", rgb(0x3a0d09), rgb(0xff8e84), nil)
    case .mismatch: ("notequal", rgb(0xff9b92), nil, rgb(0xff8e84, 0.65))
    }
    let r = NSRect(x: x, y: y, width: width, height: 34)
    let p = NSBezierPath(roundedRect: r.insetBy(dx: 0.75, dy: 0.75), xRadius: 17, yRadius: 17)
    if let fill { fill.setFill(); p.fill() }
    if let stroke { stroke.setStroke(); p.lineWidth = 1.5; p.stroke() }
    symbol(sym, x + 22, r.midY, 14, fg)
    text(v.rawValue, x + 38, y + 7, 16, .semibold, fg)
}

let icon = NSImage(contentsOfFile: "macos/design/AppIcon-1024.png")!

// 1. Hero, also the repo's social preview: icon on its own isobaths, name, the line, and a quiet line.
func hero() {
    let page = NSRect(x: 0, y: 0, width: 1280, height: 640)
    water(page, 0)
    let iconRect = NSRect(x: 96, y: 136, width: 368, height: 368)
    let lit = NSPoint(x: iconRect.minX + iconRect.width * 548 / 1024, y: iconRect.minY + iconRect.height * 572 / 1024)
    NSGraphicsContext.saveGraphicsState()
    page.clip()
    isobaths(lit.x, lit.y, from: 250, to: 1500, step: 34, alpha: 0.075)
    NSGraphicsContext.restoreGraphicsState()
    glow(lit.x, lit.y, 300, 300, rgb(0x0096d6, 0.35))
    icon.draw(in: iconRect, from: .zero, operation: .sourceOver, fraction: 1, respectFlipped: true, hints: nil)
    headline("Benthic", 500, 150, 132, kern: -3.2)
    text("Checks every reference,", 506, 330, 44, .medium, ink, kern: -0.4)
    text("before you cite it.", 506, 384, 44, .medium, ink, kern: -0.4)
    text("Free and open source  ·  macOS 13 or later", 508, 466, 24, .regular, muted)
}
png("hero", 1280, 640, hero)
png("social-preview", 1280, 640, scale: 1, hero)

// 2. What it does: the site's six-line demo list, each with its verdict and what to do about it.
let demo: [(Verdict, String, String, Bool)] = [
    (.verified, "Harris, C. R. et al. (2020). Array programming with NumPy. Nature.", "10.1038/s41586-020-2649-2  ·  PDF fetched, publisher version", false),
    (.notFound, "Smith, J. (2021). A systematic audit of citation reliability in large language models.", "No matching work found. Probably invented.", true),
    (.doi, "LeCun, Y., Bengio, Y. & Hinton, G. (2015). Deep learning. Nature.", "10.1038/nature14538  →  10.1038/nature14539", false),
    (.retracted, "Wakefield, A. J. et al. (1998). Ileal-lymphoid-nodular hyperplasia … The Lancet.", "The article was retracted. Do not cite.", true),
    (.verified, "Vaswani, A. et al. (2017). Attention is all you need.", "10.48550/arXiv.1706.03762  ·  found by title, preprint", false),
    (.mismatch, "Smith, J. (2019). Deep learning for protein folding at scale. Science.", "The DOI belongs to a different article.", true)]

// Drawn at a moment in seconds, because docs/check.webp shows the verdicts arriving one by one. check.png is the last moment.
func check(_ t: CGFloat) {
    func grow(_ from: CGFloat, _ length: CGFloat) -> CGFloat { let x = max(0, min(1, (t - from) / length)); return x * x * (3 - 2 * x) }
    func faded(_ alpha: CGFloat, _ draw: () -> Void) {
        guard alpha > 0 else { return }
        let cg = NSGraphicsContext.current!.cgContext
        cg.saveGState(); cg.setAlpha(alpha); cg.beginTransparencyLayer(auxiliaryInfo: nil); draw(); cg.endTransparencyLayer(); cg.restoreGState()
    }
    water(NSRect(x: 0, y: 0, width: 1200, height: 676), 20)
    headline("Six references from a chat answer.", 48, 40, 38, kern: -0.8)
    faded(grow(5.2, 0.4)) { headline("You can cite three.", 48 + attributed("Six references from a chat answer. ", 38, .semibold, .white, kern: -0.8).size().width, 40, 38, kern: -0.8) }
    wrapped("Benthic checks each one: does it exist, does it match the citation, was it retracted? On the page, all six looked equally plausible.",
            NSRect(x: 48, y: 96, width: 1104, height: 30), 19, .regular, muted)
    let box = NSRect(x: 48, y: 144, width: 1104, height: 492)
    panel(box)
    text("DEMO LIST FROM BENTHIC.ISOGLU.COM", box.maxX - 24 - attributed("DEMO LIST FROM BENTHIC.ISOGLU.COM", 12, .semibold, muted, kern: 1.8).size().width,
         box.minY + 18, 12, .semibold, rgb(0x7f93b5), kern: 1.8)
    for (i, (v, ref, note, bad)) in demo.enumerated() {
        let y = box.minY + 46 + CGFloat(i) * 72, start = 0.9 + CGFloat(i) * 0.7, done = grow(start + 0.45, 0.3)
        if i > 0 {
            rgb(0xa0beff, 0.12).setFill()
            NSRect(x: box.minX + 24, y: y - 1, width: box.width - 48, height: 1).fill()
        }
        faded(1 - done) {
            let r = NSRect(x: box.minX + 24, y: y + 19, width: 176, height: 34), p = NSBezierPath(roundedRect: r.insetBy(dx: 0.75, dy: 0.75), xRadius: 17, yRadius: 17)
            rgb(0xa0beff, 0.28).setStroke(); p.lineWidth = 1.5; p.stroke()
            if t > start, done == 0 { for k in 0..<3 { cyan.withAlphaComponent(0.35 + 0.65 * max(0, sin(t * 14 - CGFloat(k)))).setFill(); NSBezierPath(ovalIn: NSRect(x: r.minX + 74 + CGFloat(k) * 12, y: r.midY - 3, width: 6, height: 6)).fill() } }
        }
        faded(done) { chip(v, box.minX + 24, y + 19, width: 176) }
        text(ref, box.minX + 224, y + 10, 19, .regular, ink)
        faded(done) { text(note, box.minX + 224, y + 38, 16, .regular, bad ? rgb(0xff9b92) : muted) }
    }
}
png("check", 1200, 676) { check(99) }

// 3. How it works: the dive from your library through open access to the sea floor, and three steps.
png("how-it-works", 1200, 540) {
    let top = NSRect(x: 0, y: 0, width: 1200, height: 300)
    let zones: [CGFloat] = [84, 222]  // library | open access | no free copy
    NSGraphicsContext.saveGraphicsState()
    NSBezierPath(roundedRect: top, xRadius: 18, yRadius: 18).addClip()
    NSGradient(colors: [rgb(0x1d6fb3), rgb(0x0b2e60), rgb(0x061533), deep], atLocations: [0, 0.3, 0.72, 1], colorSpace: .sRGB)!.draw(in: top, angle: 90)
    for (i, z) in zones.enumerated() {
        let p = NSBezierPath()
        for k in 0...120 {
            let x = CGFloat(k) * 10
            let pt = NSPoint(x: x, y: z + 4 * sin(x / 90 + CGFloat(i) * 1.7) + 2 * sin(x / 37))
            k == 0 ? p.move(to: pt) : p.line(to: pt)
        }
        p.lineWidth = 1.5
        rgb(0x8fe3ff, 0.45).setStroke()
        p.stroke()
    }
    NSGraphicsContext.restoreGraphicsState()

    text("Your library", 28, 16, 18, .semibold, .white)
    text("PDFs you already have are not fetched again.", 28, 44, 15.5, .regular, rgb(0xffffff, 0.8))
    text("Open access, in this order", 28, 102, 18, .semibold, .white)
    let sources = ["arXiv", "OpenAlex", "Unpaywall", "Europe PMC", "Semantic Scholar", "CORE", "Elsevier", "Crossref"]
    for (i, s) in sources.enumerated() {
        let x = 28 + CGFloat(i % 4) * 158, y = 136 + CGFloat(i / 4) * 32
        text("\(i + 1)", x, y, 15, .semibold, cyan)
        text(s, x + 18, y, 15, .medium, ink)
    }
    text("No free copy", 28, 236, 18, .semibold, .white)
    text("Your library's proxy link, or a polite request to the authors.", 28, 264, 15.5, .regular, rgb(0xffffff, 0.72))

    // Five example sources, each sinking only as deep as it has to.
    let dives: [(CGFloat, String, Bool)] = [(24, "In your library", false), (112, "Found on arXiv", false), (160, "Found on\nUnpaywall", false),
                                             (250, "Proxy link", false), (24, "Not found:\nnever fetched", true)]
    for (i, (depth, label, invented)) in dives.enumerated() {
        let x = 700 + CGFloat(i) * 106
        if invented {
            symbol("xmark.circle", x, depth, 20, rgb(0xff8e84))
        } else {
            let trail = NSBezierPath()
            trail.move(to: NSPoint(x: x, y: 0))
            trail.line(to: NSPoint(x: x, y: depth - 10))
            trail.lineWidth = 1.5
            trail.setLineDash([3, 4], count: 2, phase: 0)
            rgb(0x8fe3ff, 0.55).setStroke()
            trail.stroke()
            glow(x, depth, 22, 22, rgb(0x8fe3ff, 0.6))
            NSColor.white.setFill()
            NSBezierPath(ovalIn: NSRect(x: x - 6, y: depth - 6, width: 12, height: 12)).fill()
        }
        wrapped(label, NSRect(x: x - 58, y: depth + 12, width: 116, height: 44), 14, .medium, invented ? rgb(0xff9b92) : ink, center: true)
    }

    let steps = [("Paste", "doc.on.clipboard", "An AI answer, BibTeX, RIS, Markdown, a list of DOIs, or a whole thesis as PDF, Word or LaTeX. Benthic finds every reference in it."),
                 ("Check", "checkmark.seal", "Each one is looked up in Crossref, OpenAlex and other registries: does it exist, does it match the citation, was it retracted?"),
                 ("Fetch", "arrow.down.doc", "Real papers come from your library first, then from open access. With no free copy, you get your library's proxy link.")]
    for (i, (title, sym, body)) in steps.enumerated() {
        let card = NSRect(x: CGFloat(i) * 408, y: 330, width: 384, height: 210)
        let p = NSBezierPath(roundedRect: card, xRadius: 16, yRadius: 16)
        rgb(0x0b1630).setFill()
        p.fill()
        line.setStroke()
        p.stroke()
        rgb(0x45d3e6).setFill()
        NSBezierPath(ovalIn: NSRect(x: card.minX + 24, y: card.minY + 24, width: 34, height: 34)).fill()
        let n = attributed("\(i + 1)", 18, .bold, rgb(0x04132e))
        n.draw(at: NSPoint(x: card.minX + 41 - n.size().width / 2, y: card.minY + 30))
        symbol(sym, card.maxX - 42, card.minY + 41, 22, rgb(0x8fe3ff, 0.8), .regular)
        text(title, card.minX + 24, card.minY + 76, 24, .semibold, .white)
        wrapped(body, NSRect(x: card.minX + 24, y: card.minY + 116, width: card.width - 48, height: 90), 16, .regular, rgb(0xdfe8f8, 0.85))
    }
}
if let frames {
    for i in 0..<112 { png("\(frames)/\(String(format: "%03d", i))", 1200, 676, scale: 1.4) { check(CGFloat(i) / 20) } }
    print("wrote the frames of check.webp")
} else { print("wrote docs/hero.png, social-preview.png, check.png, how-it-works.png") }
