// A window with nothing but a toolbar: how the system draws it, with and without its own glass, light and dark.
import SwiftUI
let plain = CommandLine.arguments.contains("plain"), dark = CommandLine.arguments.contains("dark")
let page = Color(nsColor: dark ? NSColor(red: 0.06, green: 0.07, blue: 0.09, alpha: 1) : NSColor(red: 0.95, green: 0.96, blue: 0.97, alpha: 1))
extension ToolbarContent {
    @ToolbarContentBuilder func quiet() -> some ToolbarContent {
        if #available(macOS 26, *), plain { sharedBackgroundVisibility(.hidden) } else { self }
    }
}
struct Bar: ToolbarContent {
    var body: some ToolbarContent {
        ToolbarItem(placement: .navigation) { Text("Sample").font(.system(size: 15, weight: .semibold)).fixedSize().padding(.leading, 6) }.quiet()
        ToolbarItem(placement: .principal) {
            HStack(spacing: 2) { ForEach(["One", "Two", "Three", "Four", "Last"], id: \.self) { t in
                Button {} label: { Text(t).padding(.horizontal, 15).padding(.vertical, 6).background { if t == "Last" { Capsule().fill(Color.blue.opacity(0.15)) } } }.buttonStyle(.plain)
            } }.fixedSize()
        }.quiet()
        ToolbarItem(placement: .primaryAction) { HStack { Button("Import") {}; Button {} label: { Image(systemName: "gearshape") }.buttonStyle(.plain) }.fixedSize().padding(.trailing, 6) }.quiet()
    }
}
@main struct Sample: App {
    init() { NSApplication.shared.setActivationPolicy(.regular); NSApp.appearance = NSAppearance(named: dark ? .darkAqua : .aqua); DispatchQueue.main.async { NSApp.activate(ignoringOtherApps: true) } }
    var body: some Scene {
        Window("Sample", id: "main") {
            ScrollView { VStack { ForEach(0..<40) { Text("Row \($0)").frame(maxWidth: .infinity) } } }.frame(width: 900, height: 420).background(page)
                .toolbar { Bar() }.toolbarBackground(page, for: .windowToolbar)
        }.windowToolbarStyle(.unified(showsTitle: false))
    }
}
