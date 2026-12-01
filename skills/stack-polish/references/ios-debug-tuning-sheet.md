# SwiftUI debug tuning sheet

Keep the production values in `MotionTokens`. Add the tuning sheet to an
existing debug menu behind `#if DEBUG` in the same way as its presentation
state. The example uses iOS 17+ spring APIs.

```swift
import SwiftUI

enum MotionTokens {
    static let duration: Double = 0.32
    static let bounce: Double = 0.08
    static let velocityProjection: Double = 0.16
    static let outerRadius: Double = 28
    static let spacing: Double = 12
    static let haptics = true

    static var spring: Animation {
        .interpolatingSpring(Spring(duration: duration, bounce: bounce))
    }
}

#if DEBUG
import UIKit

struct MotionTuningSheet: View {
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var duration = MotionTokens.duration
    @State private var bounce = MotionTokens.bounce
    @State private var velocityProjection = MotionTokens.velocityProjection
    @State private var outerRadius = MotionTokens.outerRadius
    @State private var spacing = MotionTokens.spacing
    @State private var haptics = MotionTokens.haptics
    @State private var seated = false
    @State private var offset: CGFloat = 0
    @State private var copied = false

    var body: some View {
        Form {
            Section("Release preview") {
                Button(seated ? "Unseat sample" : "Seat sample") {
                    settle(seated: !seated)
                }
                RoundedRectangle(cornerRadius: outerRadius)
                    .fill(.secondary.opacity(0.18))
                    .frame(height: max(116, 44 + 2 * spacing))
                    .overlay(alignment: .leading) {
                        RoundedRectangle(cornerRadius: max(0, outerRadius - spacing))
                            .fill(.tint)
                            .frame(width: 44, height: 44)
                            .padding(spacing)
                            .offset(x: offset)
                    }
                    .gesture(DragGesture()
                        .onChanged { offset = min(72, max(0, (seated ? 72 : 0) + $0.translation.width)) }
                        .onEnded { value in
                            let projected = value.predictedEndTranslation.width - value.translation.width
                            settle(seated: offset + projected * velocityProjection > 36)
                        })
                    .accessibilityHidden(true)
            }
            Section("Motion and geometry") {
                Slider(value: $duration, in: 0.18...0.65, step: 0.01) { Text("Spring duration") }
                Slider(value: $bounce, in: 0...0.35, step: 0.01) { Text("Spring bounce") }
                Slider(value: $velocityProjection, in: 0...1, step: 0.02) { Text("Velocity projection") }
                Slider(value: $outerRadius, in: 16...40, step: 1) { Text("Outer corner radius") }
                Slider(value: $spacing, in: 6...24, step: 1) { Text("Inset spacing") }
                Toggle("Haptic on seating", isOn: $haptics)
            }
            Button("Copy Swift Constants") {
                UIPasteboard.general.string = """
                static let duration: Double = \(duration)
                static let bounce: Double = \(bounce)
                static let velocityProjection: Double = \(velocityProjection)
                static let outerRadius: Double = \(outerRadius)
                static let spacing: Double = \(spacing)
                static let haptics = \(haptics)
                """
                copied = true
            }
            if copied { Text("Swift constants copied") }
        }
        .sensoryFeedback(.selection, trigger: seated) { _, newValue in haptics && newValue }
    }

    private func settle(seated target: Bool) {
        let spring = Spring(duration: duration, bounce: bounce)
        withAnimation(reduceMotion ? nil : .interpolatingSpring(spring)) {
            seated = target
            offset = target ? 72 : 0
        }
    }
}
#endif
```

Expose the geometry controls and haptic toggle only in debug builds. Test
reversal, slow drags, flicks, Dynamic Type, VoiceOver, and reduced motion.
Paste the accepted constants into `MotionTokens`, rebuild, and relaunch from
a clean process to confirm the tuned values. Build Release and verify the
debug entry point and sheet are absent.
