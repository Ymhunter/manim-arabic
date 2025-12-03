from manim import *

class TestArabic(Scene):
    def construct(self):
        t1 = Text("السلام عليكم", font="Noto Naskh Arabic", font_size=72)
        t2 = Text("مرحبا بكم في مانيم", font="Noto Sans Arabic", font_size=64)
        t3 = Text("الرياضيات جميلة", font="Amiri", font_size=70)

        group = VGroup(t1, t2, t3).arrange(DOWN, buff=0.7)

        self.play(Write(group))
        self.wait(2)
