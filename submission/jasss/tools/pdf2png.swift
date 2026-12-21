// Render page 1 of a PDF figure as a PNG or JPG (by extension) of a given pixel width on white (macOS, PDFKit).
// swift tools/pdf2png.swift in.pdf out.png 800   |   swift tools/pdf2png.swift in.pdf out.jpg 600
import PDFKit
import AppKit
let a = CommandLine.arguments
let page = PDFDocument(url: URL(fileURLWithPath: a[1]))!.page(at: 0)!
let box = page.bounds(for: .cropBox)
let w = Int(a[3])!, h = Int((Double(w) * Double(box.height) / Double(box.width)).rounded())
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: w, pixelsHigh: h, bitsPerSample: 8,
                           samplesPerPixel: 4, hasAlpha: true, isPlanar: false,
                           colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState()
let ctx = NSGraphicsContext(bitmapImageRep: rep)!
NSGraphicsContext.current = ctx
let cg = ctx.cgContext
cg.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
cg.fill(CGRect(x: 0, y: 0, width: w, height: h))
cg.scaleBy(x: CGFloat(w) / box.width, y: CGFloat(h) / box.height)
cg.translateBy(x: -box.minX, y: -box.minY)
page.draw(with: .cropBox, to: cg)
NSGraphicsContext.restoreGraphicsState()
let jpg = a[2].lowercased().hasSuffix(".jpg")
let data = jpg ? rep.representation(using: .jpeg, properties: [.compressionFactor: 0.92])!
              : rep.representation(using: .png, properties: [:])!
try! data.write(to: URL(fileURLWithPath: a[2]))
print(a[2], w, "x", h)
