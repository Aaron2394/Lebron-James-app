"""
My first app
"""

import asyncio
import random
import re
import textwrap
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import toga
from toga.style import Pack
from toga.style.pack import COLUMN, CENTER, ROW

# 76ers colors
Blue = "#006BB6"
Red = "#ED174C"
Navy = "#002B5C"
White = "#FFFFFF"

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

# Meme section. remember leave last "" if not vid.
memes = [
    ("Taco Tuesday", "resources/meme2.png", "https://youtube.com/shorts/pLTKPZjr4_o"),
    ("Life...", "resources/meme1.png", ""),
    ("Our ball", "resources/meme3.png", "https://youtube.com/shorts/i-xzH7j_2QQ"),
    ("Sunshine", "resources/meme4.png", "https://youtube.com/shorts/0fwdB_R0OJs"),
    ("Ain't finished", "resources/meme5.png", "https://youtube.com/shorts/rv-DUHpuYms"),
    ("Jr...", "resources/meme6.png", ""),
]

# Trivia questions: question, correct answer, wrong answer, wrong answer, wrong answer is the key
trivia = [
    ("How many All Star teammates has Lebron had in his career?", "32", "23", "20", "15"),
    ("What is Lebron's tequila company ", "Lobos 1707", "Teremana Tequila", "Don Julio", "DeLeón"),
    ("Which Team does Lebron's son, Bronny play for?", "Lakers", "Warriors", "Nuggets", "USC"),
    ("Whose all-time scoring record did LeBron pass in 2023?", "Kareem", "Michael Jordan", "Kevin Durant", "Jeff Teague"),
    ("Who is the GOAT of Basketball?", "Lebron James", "Steven A Smith", "Michael Jordan", "Wilt Chamberlein"),
]

# Youtube player
class VideoPage(BaseHTTPRequestHandler):
    def do_GET(self):
        video_id = re.sub(r"[^A-Za-z0-9_-]", "", self.path)
        port = self.server.server_address[1]
        page = ('<html><head><meta name="referrer" content="strict-origin-when-cross-origin">'
                '<style>html, body {height: 100%; margin: 0; background: #002B5C;}</style></head><body>'
                '<iframe width="100%" height="100%" style="border: 0;" '
                'src="https://www.youtube.com/embed/' + video_id + '?origin=http://localhost:' + str(port) + '" '
                'referrerpolicy="strict-origin-when-cross-origin" '
                'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
                'allowfullscreen></iframe></body></html>')
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        self.end_headers()
        self.wfile.write(page.encode())

    def log_message(self, *args):
        pass

class LebronApp(toga.App):
    def startup(self):
        # Start the video web server in the background (port 0 means pick any free port)
        self.video_server = HTTPServer(("localhost", 0), VideoPage)
        threading.Thread(target = self.video_server.serve_forever, daemon = True).start()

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
        self.pages = ["Timeline", "Meme's", "Trivia"]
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

        # The meme screen
        meme_top_bar = toga.Box(style=Pack(height = 12, background_color = Red))
        meme_back_button = toga.Button("Back", on_press = self.show_app_screen, style=Pack(color = White, background_color = Blue, margin = 10), )

        # Two widgets in each row, name on top and picture below
        meme_list = toga.Box(style=Pack(direction = COLUMN, background_color = Navy))
        for i in range(0, len(memes), 2):
            meme_row = toga.Box(style=Pack(direction = ROW, background_color = Navy))
            for name, picture, video in memes[i:i + 2]:
                meme_button = toga.Button(textwrap.fill(name, 14), on_press = lambda widget, name = name, picture = picture, video = video, **kwargs: self.open_meme(name, picture, video), style=Pack(color = White, background_color = Red, margin = 5), )
                meme_pic = toga.ImageView(toga.Image(picture), style=Pack(width = 150, height = 150, background_color = Blue, margin = 5), )
                meme_pic_row = toga.Box(children=[toga.Box(style=Pack(flex = 1, background_color = Blue)), meme_pic, toga.Box(style=Pack(flex = 1, background_color = Blue))], style=Pack(direction = ROW, background_color = Blue))
                meme_widget = toga.Box(children=[meme_button, meme_pic_row], style=Pack(direction = COLUMN, flex = 1, background_color = Blue, margin = 10))
                meme_row.add(meme_widget)
            # If there is an odd number, fill the empty spot
            if len(memes[i:i + 2]) == 1:
                meme_row.add(toga.Box(style=Pack(flex = 1, background_color = Navy, margin = 10)))
            meme_list.add(meme_row)

        meme_scroll = toga.ScrollContainer(content=meme_list, horizontal=False, vertical=True, style=Pack(flex = 1, background_color = Navy))
        self.meme_box = toga.Box(children=[meme_top_bar, meme_back_button, meme_scroll], style=Pack(direction = COLUMN, background_color = Navy))

        # The meme detail screen
        meme_detail_top_bar = toga.Box(style=Pack(height = 12, background_color = Red))
        meme_detail_back = toga.Button("Back", on_press = self.show_memes, style=Pack(color = White, background_color = Blue, margin = 10), )
        self.meme_title = toga.Label("", style=Pack(font_size = 22, font_weight = "bold", text_align = CENTER, color = White, background_color = Navy, margin = 10), )
        self.meme_media = toga.Box(style=Pack(direction = COLUMN, align_items = CENTER, background_color = Navy))
        self.meme_detail_box = toga.Box(children=[meme_detail_top_bar, meme_detail_back, self.meme_title, self.meme_media], style=Pack(direction = COLUMN, background_color = Navy))

        # The trivia screen
        trivia_top_bar = toga.Box(style=Pack(height = 12, background_color = Red))
        trivia_back = toga.Button("Back", on_press = self.show_app_screen, style=Pack(color = White, background_color = Blue, margin = 10), )
        self.trivia_score_label = toga.Label("", style=Pack(flex = 1, font_size = 14, font_weight = "bold", text_align = CENTER, color = White, background_color = Navy, margin = 10), )
        trivia_header = toga.Box(children=[trivia_back, self.trivia_score_label], style=Pack(direction = ROW, align_items = CENTER, background_color = Navy))

        # One big box for the question
        self.trivia_question = toga.Label("", style=Pack(font_size = 22, font_weight = "bold", text_align = CENTER, color = White, background_color = Blue, margin = 10), )
        question_top_space = toga.Box(style=Pack(flex = 1, background_color = Blue))
        question_bottom_space = toga.Box(style=Pack(flex = 1, background_color = Blue))
        question_box = toga.Box(children=[question_top_space, self.trivia_question, question_bottom_space], style=Pack(direction = COLUMN, flex = 1, background_color = Blue, margin = 10))

        # 4 answer buttons at the bottom, 2 in each row
        answer_colors = [Red, Blue, White, "#4DA3E0"]
        answer_text_colors = [White, White, Navy, White]
        self.trivia_buttons = []
        for position in range(4):
            answer_button = toga.Button("", on_press = lambda widget, position = position, **kwargs: self.answer_trivia(position), style=Pack(flex = 1, height = 90, font_size = 14, font_weight = "bold", color = answer_text_colors[position], background_color = answer_colors[position], margin = 5), )
            self.trivia_buttons.append(answer_button)
        answer_row_one = toga.Box(children=[self.trivia_buttons[0], self.trivia_buttons[1]], style=Pack(direction = ROW, background_color = Navy, margin = 5))
        answer_row_two = toga.Box(children=[self.trivia_buttons[2], self.trivia_buttons[3]], style=Pack(direction = ROW, background_color = Navy, margin = 5))

        self.trivia_box = toga.Box(children=[trivia_top_bar, trivia_header, question_box, answer_row_one, answer_row_two], style=Pack(direction = COLUMN, background_color = Navy))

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
        self.page = (self.page + 1) % len(self.pages)
        self.menu_button.text = self.pages[self.page]

    def show_previous(self, widget):
        self.page = (self.page - 1) % len(self.pages)
        self.menu_button.text = self.pages[self.page]

    def open_page(self, widget):
        # Run when the middle button is pressed
        if self.pages[self.page] == "Timeline":
            self.main_window.content = self.timeline_box
        elif self.pages[self.page] == "Meme's":
            self.main_window.content = self.meme_box
        else:
            self.start_trivia()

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

    def open_meme(self, name, picture, video):
        self.meme_title.text = textwrap.fill(name, 22)
        for child in list(self.meme_media.children):
            self.meme_media.remove(child)
        if video == "":
            self.meme_media.add(toga.ImageView(toga.Image(picture), style=Pack(width = 300, height = 300, background_color = Navy, margin = 10), ))
        else:
            # Show the video inside the app
            video_id = video.split("v=")[-1].split("&")[0].split("?")[0].split("/")[-1]
            port = self.video_server.server_address[1]
            web = toga.WebView(url = "http://localhost:" + str(port) + "/" + video_id, style=Pack(width = 350, height = 220, margin = 10))
            self.meme_media.add(web)
        self.main_window.content = self.meme_detail_box

    def show_memes(self, widget):
        # Back from a meme detail screen to the meme list
        self.main_window.content = self.meme_box

    def start_trivia(self):
        self.trivia_number = 0
        self.trivia_score = 0
        self.trivia_done = False
        self.show_trivia_question()
        self.main_window.content = self.trivia_box

    def show_trivia_question(self):
        question, correct, wrong_one, wrong_two, wrong_three = trivia[self.trivia_number]
        answers = [correct, wrong_one, wrong_two, wrong_three]
        random.shuffle(answers)
        self.trivia_correct = answers.index(correct)
        self.trivia_waiting = False
        self.trivia_question.text = textwrap.fill(question, 22)
        self.trivia_score_label.text = "Question " + str(self.trivia_number + 1) + " of " + str(len(trivia)) + "    Score: " + str(self.trivia_score)
        for position in range(4):
            self.trivia_buttons[position].text = textwrap.fill(answers[position], 14)
            self.trivia_buttons[position].enabled = True

    def answer_trivia(self, position):
        if self.trivia_done:
            # The game is over: button 1 is Play again, button 2 is Home
            if position == 0:
                self.start_trivia()
            elif position == 1:
                self.main_window.content = self.app_box
            return
        if self.trivia_waiting:
            return
        self.trivia_waiting = True
        correct = trivia[self.trivia_number][1]
        if position == self.trivia_correct:
            self.trivia_score += 1
            self.trivia_question.text = "Correct!"
        else:
            self.trivia_question.text = textwrap.fill("Wrong! The answer was " + correct, 22)
        for button in self.trivia_buttons:
            button.enabled = False
        self.add_background_task(self.next_trivia_question)

    async def next_trivia_question(self, app):
        # Pause to show answer
        await asyncio.sleep(1.5)
        if self.main_window.content != self.trivia_box:
            return
        self.trivia_number += 1
        if self.trivia_number >= len(trivia):
            self.show_trivia_results()
        else:
            self.show_trivia_question()

    def show_trivia_results(self):
        self.trivia_done = True
        self.trivia_question.text = "Game over!\nYou scored " + str(self.trivia_score) + " out of " + str(len(trivia))
        self.trivia_score_label.text = ""
        self.trivia_buttons[0].text = "Play again"
        self.trivia_buttons[1].text = "Home"
        self.trivia_buttons[0].enabled = True
        self.trivia_buttons[1].enabled = True
        self.trivia_buttons[2].text = ""
        self.trivia_buttons[3].text = ""
        self.trivia_buttons[2].enabled = False
        self.trivia_buttons[3].enabled = False
def main():
    return LebronApp()