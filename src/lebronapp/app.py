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
    ("St. Vincent-St. Mary High School", "1999 to 2003", "resources/saint.png", "resources/Lebron1.png", "PPG 25.2 | RPG 7.9 | APG 5.0",
     "Where he become the 'The Chosen one' or the 'King'. From 1999-2003 Lebron James became the most hyped prospect in NBA history,"
     " leading his school to 3 state championships and getting spotlight from national TV. "),
    ("Cleveland Cavaliers", "2003 to 2010", "resources/cavs1.png", "resources/Lebron2.png", "PPG 27.2 | RPG 7.3 | APG 7.3",
     "From 2003-2010, this was where Lebron began making his hay. Rookie of the Year and from then on quickly transitioned "
     "into becoming one of the top hoopers in the NBA. He led the Cav's to their first ever NBA finals, won back-to-back MVP's "
     "and cemented himself as one of the best in the NBA. But the team's lack of talent would lead to one of the most controversial decision's "
     "in the league's history"),
    ("Miami Heat", "2010 to 2014", "resources/heat.png", "resources/Lebron3.png", "PPG 26.9 | RPG 7.6 | APG 6.7",
     "The decision to join the Miami Heat blew up NBA twitter and the media, The best player in the league decided to join "
     "a super team with D-Wade and Chris Bosh led him to being appointed as the villain of the league, destroying competitive "
     "Basketball. In the end, it was true. 4 Straight NBA Final appearances with 2 rings, losing to the Mavericks in their legendary run "
     "and the Spurs. But with 2 more MVP's and finally getting ring's, history will say Lebron made the right choice, even if they hated him for it"),
    ("Cleveland Cavaliers (second stint)", "2014 to 2018", "resources/cavs2.png", "resources/Lebron4.png", "PPG 26.1 | RPG 7.7 | APG 8.0",
     "The King's returns to his hometown team, joining first overall pick Kyrie Irving to bring a championship home to Cleveland. And his second stint "
     "did not disappoint. Yet again going to 4 straight finals. Except the King had to go against the greatest team ever assembled, the Golden State Warriors. "
     "While Lebron and the Cav's dominated the east, there was always the wall in the west. Until the Cleveland Cavaliers pulled off the greatest comeback in "
     "NBA history, down 3-1 and winning 4 straight to win Cleveland's FIRST NBA ring. Doing what has never been done before. While further cementing himself "
     "as the greatest Basketball player of all time, with 2018 Lebron being touted as the best player in history. Unfortunately they only ever won 1 title and "
     "team issues led to Lebron's departure in 2018."),
    ("Los Angeles Lakers", "2018 to 2026", "resources/lakers.png", "resources/Lebron5.png", "PPG 25.9 | RPG 7.7 | APG 7.9",
     "With what many believed was the time that father time finally caught up to Bron, fans were in for another half a decade of dominance from the King."
     "In Los Angeles he'd come out swinging with a potential MVP season that was derailed by injury, covid followed but still couldn't stop the GOAT, where"
     "Lebron James and the Los Angeles Lakers would win the 2020 bubble championship, giving Lebron James his 5th ever ring and letting naysayers know the King "
     "was still here. While during the rest of his time with the Lakers, they struggled to get consistent success deep into the playoffs, this was a period where "
     "Lebron lamented himself as the greatest of all time. Noticeably passing Kareem-Abdul-Jabbar's all time scoring record, one where many thought was impossible "
     "to beat."),
    ("Philadelphia 76ers", "2026", "resources/76.png", "resources/Lebron6.png", "PPG 18.1 | RPG 6.8 | APG 6.7",
     "Now, we arrive as present day where at the age of 41, Lebron James is still able to be a quality player on a winning team. Going the 76ers in hope to "
     "win another ring. While his time as being the top dog of the NBA has ended, Lebron James is still a quality player with his basketball iq and surprising "
     "athleticism left to contribute significantly to a team thats favored to win the finals. But we'll have to wait to see how the GOAT's career ends."),
]

class LebronApp(toga.App):
    def startup(self):
        # Space at the top
        top_space = toga.Box(style = Pack(flex = 1, background_color = Navy))

        # Picture of LeBron
        lebron_pic = toga.ImageView(toga.Image("resources/Lebron.png"), style=Pack(width = 280, height = 325, background_color = Navy, margin = 10), )

        title = toga.Label("LeBron James", style = Pack(font_size = 30, font_weight = "bold",
                                                      text_align = CENTER, color = White, background_color = Navy, margin = 10), )
        red_line = toga.Box(style = Pack(width = 120, height = 4, background_color = Red))

        subtitle = toga.Label("His career story", style = Pack(font_size = 14, text_align = CENTER,
                                                             color = White, background_color = Navy, margin = 10), )

        # The Start button
        button = toga.Button("Start", on_press = self.show_app_screen, style = Pack(color = White, background_color = Red, margin = 20), )

        # Space aestetics
        bottom_space = toga.Box(style = Pack(flex = 1, background_color = Navy))

        self.splash_box = toga.Box(
            children = [top_space, lebron_pic, title, red_line, subtitle, button, bottom_space],
            style = Pack(direction = COLUMN, align_items = CENTER, background_color = Navy),
        )

        # The main app screen
        top_bar = toga.Box(style=Pack(height = 12, background_color = Red))

        # Pictures of LeBron for the top and bottom of the main screen
        top_pic = toga.ImageView(toga.Image("resources/highschoolbron.webp"), style=Pack(width = 200, height = 230, background_color = Navy, margin = 10), )
        top_pic_row = toga.Box(children=[toga.Box(style=Pack(flex = 1, background_color = Navy)), top_pic, toga.Box(style=Pack(flex = 1, background_color = Navy))], style=Pack(direction = ROW, background_color = Navy))
        bottom_pic = toga.ImageView(toga.Image("resources/76xer.webp"), style=Pack(width = 200, height = 230, background_color = Navy, margin = 10), )
        bottom_pic_row = toga.Box(children=[toga.Box(style=Pack(flex = 1, background_color = Navy)), bottom_pic, toga.Box(style=Pack(flex = 1, background_color = Navy))], style=Pack(direction = ROW, background_color = Navy))

        # Buttons for the timeline
        self.pages = ["Timeline", "Meme's"]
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

        # creates the button for each timeline team
        timeline_list = toga.Box(style=Pack(direction = COLUMN, background_color = Navy))
        for name, years, logo, picture, stats, summary in timeline:
            # The lambda remembers which team this button is for
            team_button = toga.Button(textwrap.fill(name, 20) + "\n" + years, on_press=lambda widget, name=name, years=years, logo=logo, stats=stats, summary=summary, **kwargs: self.open_detail(name, years, logo, stats, summary), style=Pack(flex=1, height=80, color=White, background_color=Blue, margin=10), )
            team_logo = toga.ImageView(toga.Image(logo), style=Pack(width = 50, height = 50, background_color = Blue, margin = 10), )
            team_pic = toga.ImageView(toga.Image(picture), style=Pack(width = 50, height = 50, background_color = Blue, margin = 10), )
            team_row = toga.Box(children=[team_logo, team_button, team_pic], style=Pack(direction = ROW, align_items = CENTER, background_color = Blue, margin = 10))
            timeline_list.add(team_row)

        timeline_scroll = toga.ScrollContainer(content=timeline_list, horizontal=False, vertical=True, style=Pack(flex = 1, background_color = Navy))
        self.timeline_box = toga.Box(children=[timeline_top_bar, back_button, timeline_scroll], style=Pack(direction = COLUMN, background_color = Navy))

        # The detail screen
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

        # Phone window
        self.main_window = toga.MainWindow(
            title = self.formal_name,
            size = (390, 760),
            resizable = False,
        )
        self.main_window.content = self.splash_box
        self.main_window.show()

    def show_app_screen(self, widget):
        self.main_window.content = self.app_box

    def show_next(self, widget):
        # Go to the next button and can go back button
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
        # Back from a  detail screen to the timeline
        self.main_window.content = self.timeline_box
def main():
    return LebronApp()