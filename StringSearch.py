from manim import *

BACKGROUND_COLOR = WHITE
HIGHLIGHT_COLOR = "#e91d63"
SECONDARY_COLOR = "#1976d2"
TEXT_COLOR = "#424242"

config.background_color = BACKGROUND_COLOR
Text.set_default(color=TEXT_COLOR)
MathTex.set_default(color=TEXT_COLOR)
# Define Text and Pattern
TEXT_STR = "abc1*abc1*abc2"
PATTERN_STR = "abc1*abc2"

# Create Text Grid
TEXT_GRID = VGroup(*[Square(side_length=0.6, color=BLACK) for _ in TEXT_STR]).arrange(RIGHT, buff=0.1)
TEXT_CHARS = VGroup(*[Text(char, font_size=24).move_to(square.get_center()) for char, square in zip(TEXT_STR, TEXT_GRID)])

TEXT_GROUP = VGroup(TEXT_GRID, TEXT_CHARS)#.move_to(UP * 0.5)
TEXT_LABEL = Text("Text:", font_size=20).next_to(TEXT_GROUP, LEFT, buff=0.4)


# Create Pattern Grid
PATTERN_GRID = VGroup(*[Square(side_length=0.6, color=YELLOW) for _ in PATTERN_STR]).arrange(RIGHT, buff=0.1)
PATTERN_CHARS = VGroup(*[Text(char, font_size=24).move_to(square.get_center()) for char, square in zip(PATTERN_STR, PATTERN_GRID)])
PATTERN_GROUP = VGroup(PATTERN_GRID, PATTERN_CHARS)
# Align pattern initially with the start of the text
PATTERN_GROUP.next_to(TEXT_GROUP, DOWN, buff=0.5, aligned_edge=LEFT)

PATTERN_LABEL = Text("Pattern:", font_size=20).next_to(PATTERN_GROUP, LEFT, buff=0.4)
STEP_WIDTH = TEXT_GRID[1].get_center()[0] - TEXT_GRID[0].get_center()[0]

TITLE = Text("String Matching: Naive vs KMP", font_size=40, color=HIGHLIGHT_COLOR)

class StringSearchScene(Scene):
    def play_title(self):
        # Title
        self.play(Write(TITLE))
        self.wait(1)
        self.play(TITLE.animate.to_edge(UP, buff=0.5))
    # Helper function to animate block highlights
    def highlight_match(self, text_grid, pattern_grid, t_idx, p_idx, is_match):
        color = GREEN if is_match else HIGHLIGHT_COLOR
        self.play(
            text_grid[t_idx].animate.set_fill(color, opacity=1),
            pattern_grid[p_idx].animate.set_fill(color, opacity=1),
            run_time=0.4
        )

    # Helper function to reset block colors back to normal
    def reset_colors(self, text_grid, pattern_grid):
        self.play(
            *[square.animate.set_fill(BLACK, opacity=0.0) for square in text_grid],
            *[square.animate.set_fill(BLACK, opacity=0.0) for square in pattern_grid],
            run_time=0.3
        )

class NaiveAnimation(StringSearchScene):
    def construct(self):
        self.play_title()
        # -------------------------------------------------------------
        # SECTION 1: Naive Algorithm Visualization
        # -------------------------------------------------------------
        naive_title = Text("1. Naive Algorithm (Brute Force)", font_size=28, color=SECONDARY_COLOR).next_to(TITLE, DOWN, buff=0.5)
        self.play(Write(naive_title))

        # Label for Text
        self.play(FadeIn(TEXT_GROUP), FadeIn(TEXT_LABEL))

        self.play(FadeIn(PATTERN_GROUP), FadeIn(PATTERN_LABEL))
        self.wait(1)

        # Naive Simulation steps to show

        self.naive_search(TEXT_STR, PATTERN_STR, TEXT_GRID, PATTERN_GRID, PATTERN_GROUP)

        self.play(FadeOut(*self.mobjects))

    def naive_search(self, text, pattern, text_grid, pattern_grid, pattern_group):

        for i in range(len(text) - len(pattern) + 1):
            for j in range(len(pattern)):
                MATCH = text[i+j] == pattern[j]
                self.highlight_match(text_grid, pattern_grid, i+j, j, MATCH)
                if not MATCH:
                    break

            self.wait(0.5)
            self.reset_colors(text_grid, pattern_grid)
            self.play(pattern_group.animate.shift(RIGHT * STEP_WIDTH))


class KMPAnimation(StringSearchScene):
    def construct(self):
        self.play_title()
        # -------------------------------------------------------------
        # SECTION 2: KMP Algorithm Visualization
        # -------------------------------------------------------------
        kmp_title = Text("2. Knuth-Morris-Pratt (KMP) Algorithm", font_size=28, color=SECONDARY_COLOR).next_to(TITLE, DOWN, buff=0.5)
        self.play(Write(kmp_title))

        # Re-create text and pattern groups
        #TEXT_GROUP.move_to(UP * 0.8)
        #PATTERN_GROUP.next_to(TEXT_GROUP, DOWN, buff=0.4, aligned_edge=LEFT)
        self.play(FadeIn(TEXT_GROUP), FadeIn(PATTERN_GROUP), FadeIn(TEXT_LABEL), FadeIn(PATTERN_LABEL))

        # Show the LPS (Longest Prefix Suffix) / Failure Function table
        lps_title = Text(f"LPS Table for '{PATTERN_STR}':", font_size=18).next_to(PATTERN_GROUP, DOWN*2, buff=0.4, aligned_edge=LEFT)

        _lps = self.make_lps(PATTERN_STR)
        lps_table = MobjectTable(
                [list(map(Text, PATTERN_STR)),
                 list(map(lambda x: Text(str(x)), _lps))
                 ],
            row_labels=[Text("Char"), Text("LPS")],
            line_config={"color": TEXT_COLOR},
            include_outer_lines=True
        ).scale(0.4).next_to(lps_title, RIGHT, buff=0.4)
        self.play(FadeIn(lps_title), FadeIn(lps_table))
        self.wait(1)

        self.kmp_search(TEXT_STR, PATTERN_STR, TEXT_GRID, PATTERN_GRID, PATTERN_GROUP)

        """
        # KMP Logic Explanation
        explanation = Text("Mismatch at pattern[3] ('C'). LPS[2] = 1.\nShift pattern to align prefix with matched suffix!", 
                           font_size=16, color=ORANGE).to_edge(DOWN, buff=0.5)
        self.play(Write(explanation))
        self.wait(2)
        """

        # End scene gracefully
        self.play(FadeOut(*self.mobjects))

    def make_lps(self, pattern):
        lps = [0]*len(pattern)
        longest = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[longest]:
                longest += 1
                lps[i] = longest
                i += 1
            else:
                if longest != 0:
                    longest = lps[longest - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps
    def kmp_search(self, text, pattern, text_grid, pattern_grid, pattern_group):
        lps = self.make_lps(pattern)

        i = 0
        j = 0
        while i < len(text):
            
            if text[i] == pattern[j]:
                self.highlight_match(text_grid, pattern_grid, i, j, True)

                i += 1
                j += 1

                if j == len(pattern):
                    self.wait(2)
                    return 

            else:
                self.highlight_match(text_grid, pattern_grid, i, j, False)
                _j = j
                if j != 0:
                    j = lps[j-1]
                    self.play(pattern_group.animate.shift(RIGHT * STEP_WIDTH * (_j - j)))
                else:
                    i += 1
                    self.play(pattern_group.animate.shift(RIGHT * STEP_WIDTH))
                self.reset_colors(text_grid, pattern_grid)
