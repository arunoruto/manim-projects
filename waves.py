import numpy as np
from manim import (
    BLUE,
    Axes,
    DecimalNumber,
    Scene,
    ValueTracker,
    VGroup,
    always_redraw,
    random_bright_color,
)


def wave(
    x,
    f,
    a=1.0,
    p=0.0,
):
    return a * np.sin(f * x + p)


class Waves(Scene):
    def construct(self):
        np.random.seed(42)
        n = 5
        y_scale = 4
        axes = Axes(x_range=[-10, 10], y_range=[i * y_scale for i in [-1, 1]])
        # self.add(axes)

        time_tracker = ValueTracker(0)
        time_value = time_tracker.get_value()
        frequencies = np.random.rand(n) * 4
        amplitudes = np.random.rand(n)
        waves = [
            (lambda x, f=f, a=a, p=time_value: wave(x, f, a, p))
            for (f, a) in zip(frequencies, amplitudes, strict=True)
        ]
        COLORS = [random_bright_color() for _ in range(n)]

        group = VGroup(
            *[
                always_redraw(lambda w=w: axes.plot(w, color=BLUE).set_color(COLORS[i]))  # pyright:ignore
                for (i, w) in enumerate(waves)
            ]
        )
        self.add(group)

        self.wait(3)
        self.play(time_tracker.animate.set_value(5), run_time=5)

        # graph = axes.plot(lambda x: np.sum([w(x) for w in waves]), color=BLUE)
        # self.add(graph, axes)
        # self.play(ApplyPointwiseFunction(lambda x: x * 2, graph))
