from manim import *

# Define Text and Pattern
TEXT_STR = "ABABDABACD"
PATTERN_STR = "ABACD"

# Create Text Grid
TEXT_GRID = VGroup(*[Square(side_length=0.6) for _ in TEXT_STR]).arrange(RIGHT, buff=0.1)
TEXT_CHARS = VGroup(*[Text(char, font_size=24).move_to(square.get_center()) for char, square in zip(TEXT_STR, TEXT_GRID)])
TEXT_GROUP = VGroup(TEXT_GRID, TEXT_CHARS).move_to(UP * 0.5)

# Create Pattern Grid
PATTERN_GRID = VGroup(*[Square(side_length=0.6, color=YELLOW) for _ in PATTERN_STR]).arrange(RIGHT, buff=0.1)
PATTERN_CHARS = VGroup(*[Text(char, font_size=24).move_to(square.get_center()) for char, square in zip(PATTERN_STR, PATTERN_GRID)])
PATTERN_GROUP = VGroup(PATTERN_GRID, PATTERN_CHARS)

class NaiveVsKMPAnimation(Scene):
    def construct(self):
        # Title
        title = Text("String Matching: Naive vs KMP", font_size=40)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP, buff=0.5))


        # -------------------------------------------------------------
        # SECTION 1: Naive Algorithm Visualization
        # -------------------------------------------------------------
        naive_title = Text("1. Naive Algorithm (Brute Force)", font_size=28, color=BLUE).next_to(title, DOWN, buff=0.5)
        self.play(Write(naive_title))

        # Label for Text
        text_label = Text("Text:", font_size=20).next_to(TEXT_GROUP, LEFT, buff=0.4)
        self.play(FadeIn(TEXT_GROUP), FadeIn(text_label))

        
        # Align pattern initially with the start of the text
        PATTERN_GROUP.next_to(TEXT_GROUP, DOWN, buff=0.5, aligned_edge=LEFT)
        pattern_label = Text("Pattern:", font_size=20).next_to(PATTERN_GROUP, LEFT, buff=0.4)
        self.play(FadeIn(PATTERN_GROUP), FadeIn(pattern_label))
        self.wait(1)

        # Naive Simulation steps to show
        # Shift 0: Match A, B, A, Mismatch B vs C
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 0, 0, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 1, 1, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 2, 2, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 3, 3, False) 
        self.wait(1)
        
        # Reset colors
        self.reset_colors(TEXT_GRID, PATTERN_GRID)

        # Naive shifts by exactly 1 position
        step_width = TEXT_GRID[1].get_center()[0] - TEXT_GRID[0].get_center()[0]
        self.play(PATTERN_GROUP.animate.shift(RIGHT * step_width))
        
        # Shift 1: Mismatch immediately (B vs A)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 1, 0, False)
        self.wait(0.5)
        self.reset_colors(TEXT_GRID, PATTERN_GRID)

        # Naive shifts by 1 position again
        self.play(PATTERN_GROUP.animate.shift(RIGHT * step_width))

        # Shift 2: Mismatch immediately (A vs A, B vs B, D vs A -> Mismatch)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 2, 0, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 3, 1, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 4, 2, False)
        self.wait(0.5)
        self.reset_colors(TEXT_GRID, PATTERN_GRID)

        # Clear Naive setup for KMP
        self.play(
            FadeOut(TEXT_GROUP), FadeOut(PATTERN_GROUP), 
            FadeOut(text_label), FadeOut(pattern_label),
            FadeOut(naive_title)
        )

        # -------------------------------------------------------------
        # SECTION 2: KMP Algorithm Visualization
        # -------------------------------------------------------------
        kmp_title = Text("2. Knuth-Morris-Pratt (KMP) Algorithm", font_size=28, color=GREEN).next_to(title, DOWN, buff=0.5)
        self.play(Write(kmp_title))

        # Re-create text and pattern groups
        TEXT_GROUP.move_to(UP * 0.8)
        PATTERN_GROUP.next_to(TEXT_GROUP, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(FadeIn(TEXT_GROUP), FadeIn(PATTERN_GROUP), FadeIn(text_label), FadeIn(pattern_label))

        # Show the LPS (Longest Prefix Suffix) / Failure Function table
        lps_title = Text("LPS Table for 'ABACD':", font_size=18).next_to(PATTERN_GROUP, DOWN, buff=0.4, aligned_edge=LEFT)
        lps_table = MobjectTable(
            [[Text("A"), Text("B"), Text("A"), Text("C"), Text("D")],
             [Text("0"), Text("0"), Text("1"), Text("0"), Text("0")]],
            row_labels=[Text("Char"), Text("LPS")],
            include_outer_lines=True
        ).scale(0.4).next_to(lps_title, RIGHT, buff=0.4)
        
        self.play(FadeIn(lps_title), FadeIn(lps_table))
        self.wait(1)

        # Step 0: Match A, B, A, Mismatch at index 3 (B vs C)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 0, 0, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 1, 1, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 2, 2, True)
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 3, 3, False)
        self.wait(1)

        # KMP Logic Explanation
        explanation = Text("Mismatch at pattern[3] ('C'). LPS[2] = 1.\nShift pattern to align prefix with matched suffix!", 
                           font_size=16, color=ORANGE).to_edge(DOWN, buff=0.5)
        self.play(Write(explanation))
        self.wait(2)

        self.reset_colors(TEXT_GRID, PATTERN_GRID)
        
        # Smart Shift: KMP skips the redundant check. 
        # Instead of shifting by 1, it shifts by (mismatched_index - LPS[mismatched_index - 1]) -> 3 - 1 = 2 slots.
        self.play(
            PATTERN_GROUP.animate.shift(RIGHT * (step_width * 2)),
            FadeOut(explanation)
        )

        # Now check after smart shift: Text index 3 ('B') vs Pattern index 1 ('B')
        self.highlight_match(TEXT_GRID, PATTERN_GRID, 3, 1, True)
        self.wait(1)
        self.reset_colors(TEXT_GRID, PATTERN_GRID)
        
        # End scene gracefully
        self.play(FadeOut(*self.mobjects))

    # Helper function to animate block highlights
    def highlight_match(self, text_grid, pattern_grid, t_idx, p_idx, is_match):
        color = GREEN if is_match else RED
        self.play(
            text_grid[t_idx].animate.set_fill(color, opacity=0.5),
            pattern_grid[p_idx].animate.set_fill(color, opacity=0.5),
            run_time=0.4
        )

    # Helper function to reset block colors back to normal
    def reset_colors(self, text_grid, pattern_grid):
        self.play(
            *[square.animate.set_fill(BLACK, opacity=0.0) for square in text_grid],
            *[square.animate.set_fill(BLACK, opacity=0.0) for square in pattern_grid],
            run_time=0.3
        )
