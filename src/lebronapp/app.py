"""
My first app
"""

import textwrap

import toga
from toga.style import Pack
from toga.style.pack import COLUMN, CENTER, ROW

# 76ers colors
Blue = "#006BB6"
Red = "#ED174C"
Navy = "#002B5C"
White = "#FFFFFF"

# Career timeline (name, years, logo, picture, stats, summary)
# The logo shows on the left of the button and on the team page
# The picture shows on the right of the button
# Change the logo to a team logo later, like "resources/cavs.png"
# Type the real stats and summary in for each team
timeline = [
    ("St. Vincent-St. Mary High School", "1999 to 2003", "resources/saint.png", "resources/Lebron.png", "PPG -- | RPG -- | APG --", "High school star in Akron, Ohio."),
    ("Cleveland Cavaliers", "2003 to 2010", "resources/cavs1.png", "resources/Lebron.png", "PPG -- | RPG -- | APG --", "Drafted first overall in 2003."),
    ("Miami Heat", "2010 to 2014", "resources/heat.png", "resources/Lebron.png", "PPG -- | RPG -- | APG --", "Won NBA titles in 2012 and 2013."),
    ("Cleveland Cavaliers (second stint)", "2014 to 2018", "resources/cavs2.png", "resources/Lebron.png", "PPG -- | RPG -- | APG --", "Returned to Cleveland and won the 2016 NBA title."),
    ("Los Angeles Lakers", "2018 to 2026", "resources/lakers.png", "resources/Lebron.png", "PPG -- | RPG -- | APG --", "Won the 2020 NBA title and became the all-time leading scorer in 2023."),
    ("Philadelphia 76ers", "2026", "resources/76.png", "resources/Lebron.png", "PPG -- | RPG -- | APG --", "Joined the 76ers in 2026."),
]

class LebronApp(toga.App):
    def startup(self):
        # Space at the top
        top_space = toga.Box(style = Pack(flex = 1, background_color = Navy))

        # Picture of LeBron
        lebron_pic = toga.ImageView(toga.Image("resources/Lebron.png"), style=Pack(width = 280, height = 325, background_color = Navy, margin = 10), )

        # Title
        title = toga.Label("LeBron James", style = Pack(font_size = 30, font_weight = "bold",
                                                      text_align = CENTER, color = White, background_color = Navy, margin = 10), )

        red_line = toga.Box(style = Pack(width = 120, height = 4, background_color = Red))

        # Subtitle
        subtitle = toga.Label("His career story", style = Pack(font_size = 14, text_align = CENTER,
                                                             color = White, background_color = Navy, margin = 10), )

        # The Start button
        button = toga.Button("Start", on_press = self.show_app_screen, style = Pack(color = White, background_color = Red, margin = 20), )

        # Space at the bottom
        bottom_space = toga.Box(style = Pack(flex = 1, background_color = Navy))

        self.splash_box = toga.Box(
            children = [top_space, lebron_pic, title, red_line, subtitle, button, bottom_space],
            style = Pack(direction = COLUMN, align_items = CENTER, background_color = Navy),
        )

        # The main app screen (blank)
        top_bar = toga.Box(style=Pack(height = 12, background_color = Red))

        # Pictures of LeBron for the top and bottom of the main screen
        top_pic = toga.ImageView(toga.Image("resources/highschoolbron.webp"), style=Pack(width = 200, height = 230, background_color = Navy, margin = 10), )
        top_pic_row = toga.Box(children=[toga.Box(style=Pack(flex = 1, background_color = Navy)), top_pic, toga.Box(style=Pack(flex = 1, background_color = Navy))], style=Pack(direction = ROW, background_color = Navy))
        bottom_pic = toga.ImageView(toga.Image("resources/76xer.webp"), style=Pack(width = 200, height = 230, background_color = Navy, margin = 10), )
        bottom_pic_row = toga.Box(children=[toga.Box(style=Pack(flex = 1, background_color = Navy)), bottom_pic, toga.Box(style=Pack(flex = 1, background_color = Navy))], style=Pack(direction = ROW, background_color = Navy))

        # Buttons you flip through, one at a time
        self.pages = ["Timeline", "Placeholder"]
        self.page = 0
        left_arrow = toga.Button("<", on_press = self.show_previous, style=Pack(width = 50, height = 60, font_size = 16, color = White, background_color = Blue, margin = 10), )
        self.menu_button = toga.Button(self.pages[0], on_press = self.open_page, style=Pack(width = 200, height = 60, font_size = 16, color = White, background_color = Red, margin = 10), )
        right_arrow = toga.Button(">", on_press = self.show_next, style=Pack(width = 50, height = 60, font_size = 16, color = White, background_color = Blue, margin = 10), )
        left_gap = toga.Box(style=Pack(flex = 1, background_color = Navy))
        right_gap = toga.Box(style=Pack(flex = 1, background_color = Navy))
        button_row = toga.Box(children=[left_gap, left_arrow, self.menu_button, right_arrow, right_gap], style=Pack(direction = ROW, background_color = Navy))

        # Space above and below so the buttons sit in the middle
        menu_top_space = toga.Box(style=Pack(flex = 1, background_color = Navy))
        menu_bottom_space = toga.Box(style=Pack(flex = 1, background_color = Navy))

        self.app_box = toga.Box(children=[top_bar, top_pic_row, menu_top_space, button_row, menu_bottom_space, bottom_pic_row], style=Pack(direction = COLUMN, background_color = Navy))

        # The timeline screen
        timeline_top_bar = toga.Box(style=Pack(height = 12, background_color = Red))
        back_button = toga.Button("Back", on_press = self.show_app_screen, style=Pack(color = White, background_color = Blue, margin = 10), )

        # One button for each team, with a logo on the left and a small picture on the right
        timeline_list = toga.Box(style=Pack(direction = COLUMN, background_color = Navy))
        for name, years, logo, picture, stats, summary in timeline:
            # The lambda remembers which team this button is for
            team_button = toga.Button(name + "\n" + years, on_press = lambda widget, name = name, years = years, logo = logo, stats = stats, summary = summary, **kwargs: self.open_detail(name, years, logo, stats, summary), style=Pack(flex = 1, height = 70, color = White, background_color = Blue, margin = 10), )
            team_logo = toga.ImageView(toga.Image(logo), style=Pack(width = 50, height = 50, background_color = Blue, margin = 10), )
            team_pic = toga.ImageView(toga.Image(picture), style=Pack(width = 50, height = 50, background_color = Blue, margin = 10), )
            team_row = toga.Box(children=[team_logo, team_button, team_pic], style=Pack(direction = ROW, align_items = CENTER, background_color = Blue, margin = 10))
            timeline_list.add(team_row)

        timeline_scroll = toga.ScrollContainer(content=timeline_list, horizontal=False, vertical=True, style=Pack(flex = 1, background_color = Navy))
        self.timeline_box = toga.Box(children=[timeline_top_bar, back_button, timeline_scroll], style=Pack(direction = COLUMN, background_color = Navy))

        # The detail screen (one screen that changes for each team)
        detail_top_bar = toga.Box(style=Pack(height = 12, background_color = Red))
        detail_back = toga.Button("Back", on_press = self.show_timeline, style=Pack(color = White, background_color = Blue, margin = 10), )

        # Team icon and team name
        self.detail_icon = toga.ImageView(toga.Image("resources/Lebron.png"), style=Pack(width = 60, height = 60, background_color = Navy, margin = 10), )
        self.detail_title = toga.Label("", style=Pack(flex = 1, font_size = 22, font_weight = "bold", color = White, background_color = Navy, margin = 10), )
        detail_header = toga.Box(children=[self.detail_icon, self.detail_title], style=Pack(direction = ROW, align_items = CENTER, background_color = Navy))

        # Years, stats line, and summary
        self.detail_years = toga.Label("", style=Pack(font_size = 16, text_align = CENTER, color = Red, background_color = Navy, margin = 10), )
        self.detail_stats = toga.Label("", style=Pack(font_size = 14, font_weight = "bold", text_align = CENTER, color = White, background_color = Blue, margin = 10), )
        self.detail_summary = toga.Label("", style=Pack(font_size = 14, text_align = CENTER, color = White, background_color = Navy, margin = 10), )

        self.detail_box = toga.Box(children=[detail_top_bar, detail_back, detail_header, self.detail_years, self.detail_stats, self.detail_summary], style=Pack(direction = COLUMN, background_color = Navy))

        # Phone sized window
        self.main_window = toga.MainWindow(
            title = self.formal_name,
            size = (390, 760),
            resizable = False,
        )
        self.main_window.content = self.splash_box
        self.main_window.show()

    def show_app_screen(self, widget):
        # Run when start pressed
        self.main_window.content = self.app_box

    def show_next(self, widget):
        # Go to the next button (goes back to the start after the last one)
        self.page = (self.page + 1) % len(self.pages)
        self.menu_button.text = self.pages[self.page]

    def show_previous(self, widget):
        # Go to the previous button
        self.page = (self.page - 1) % len(self.pages)
        self.menu_button.text = self.pages[self.page]

    def open_page(self, widget):
        # Run when the middle button is pressed
        if self.pages[self.page] == "Timeline":
            self.main_window.content = self.timeline_box

    def open_detail(self, name, years, logo, stats, summary):
        # Fill in the detail screen for the team that was pressed
        self.detail_icon.image = toga.Image(logo)
        self.detail_title.text = textwrap.fill(name, 18)
        self.detail_years.text = years
        self.detail_stats.text = stats
        self.detail_summary.text = textwrap.fill(summary, 36)
        self.main_window.content = self.detail_box

    def show_timeline(self, widget):
        # Back from a detail screen to the timeline
        self.main_window.content = self.timeline_box
def main():
    return LebronApp()