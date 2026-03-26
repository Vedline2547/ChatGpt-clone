from flet import*
from data import*
class Navbar(ResponsiveRow):
    def submit(self,event):
        self.applogo.visible=False
        self.responsive_prompt.visible=False
        self.conversations.visible=True
        text_input = event.control.value
        input_value=Text(value=text_input)
        self.query.content.controls.append(input_value)
        self.conversations.controls.extend([self.query,self.response])
        self.input.value=""
        self.update()

    def input_on_change(self,event):
        self.send_message_btn.icon_color = Colors.GREY_400  if self.input.value=="" else Colors.GREEN_400
        self.update()
    def send_message(self,e):
        pass
    def close_sidebar(self,e):
        self.left_navbar.visible=False
        self.text_interface.col = {"lg":12}
        self.applogo.margin = Margin.only(bottom=250,top=50,left=470)
        self.sidebar.visible = True
        self.update()
    def open_sidebar(self,e):
        self.left_navbar.visible = True
        self.text_interface.col = {"lg":10}
        self.applogo.margin = Margin.only(bottom=250,top=50,left=350)
        self.sidebar.visible= False
        self.update()
    def prompt_hover(self,event):
        event.control.bgcolor = Colors.GREY_700 if event.data else Colors.GREY_900
        event.control.content.controls[-1].visible = True if event.data else False
        event.control.update()
    def new_chat(self,event):
        chat=Row(
            controls=[
                Icon(Icons.MODE_COMMENT_OUTLINED,color=Colors.GREY_500),
                Text("New chat",color=Colors.WHITE)
            ]
        )
        self.chat_history.controls.insert(0,chat)
        self.update()
    def __init__(self):
        super().__init__()
        self.response= Container(
            alignment=Alignment.TOP_LEFT,
            padding=Padding.symmetric(horizontal=50,vertical=10),
            bgcolor = Colors.GREY_900,
            content=Row(
                wrap=True,
                controls=[
                    Image(
                        src=IMAGE_URL,
                        height=25,
                        width=25
                    ),
                    Text(value="Some Random Response")
                ]
            )
        )
        self.query=Container(
            alignment=Alignment.TOP_LEFT,
            padding=Padding.symmetric(horizontal=50,vertical=10),
            bgcolor=Colors.GREY_900,
            content=Row(
                wrap=True,
                controls=[
                    Image(
                        src=IMAGE_URL,
                        height=25,
                        width=25
                    )
                ]
            )
        )
        self.conversations=ListView(height=600,width=1000,expand=True,visible=False,spacing=20,auto_scroll=True)
        self.input=CupertinoTextField(
            bgcolor=Colors.GREY_900,
            cursor_height=25,
            cursor_width=1,
            placeholder_text="Send Message",
            on_change=self.input_on_change,
            on_submit=self.submit
        )
        self.send_message_btn = IconButton(
            icon=Icons.SEND,
            icon_color=Colors.GREY_400,
            tooltip= "Send Message"
        )
        self.send_stack = Stack(
            controls= [
                Container(
                    margin = Margin.only(top=5),
                    height=60,
                    width=1000,
                    border_radius=10,
                    padding=Padding.symmetric(horizontal=15,vertical=5),
                    bgcolor=Colors.GREY_900,
                    content=self.input,
                    shadow=BoxShadow(
                        spread_radius=1,
                        blur_radius=15,
                        offset=Offset(0,0),
                        color=Colors.with_opacity(0.4,Colors.WHITE)
                    )
                ),
                Container(
                    bgcolor=Colors.GREY_900,
                    content=self.send_message_btn,
                    margin = Margin.only(left=870,top=15,right=15),
                    height=20,
                    width=20,
                    padding=2,
                    on_click=self.send_message
                )
            ]
        )
        self.sidebar= Container(
            border=Border.all(1,Colors.GREY_400),
            border_radius=10,
            content=TextButton(
                content="",
                icon=Icons.VIEW_SIDEBAR_OUTLINED,
                icon_color=Colors.GREY_500,
                style=ButtonStyle(
                    color=Colors.GREY_500
                ),
                tooltip="Open Sidebar",
                on_click=self.open_sidebar
            ),
            visible=False
        )
        self.prompts=[]
        for button in DEFAULT_PROMPTS:
            prompt= Container(
                alignment=Alignment.TOP_LEFT,
                padding = 5,
                border=Border.all(1,color=Colors.GREY_500),
                border_radius=10,
                height=50,
                width=120,
                col={"lg":6},
                # bgcolor=Colors.GREY_900,
                on_hover=self.prompt_hover,
                content= Row(
                    controls=[
                        Text(
                            value=button[0],
                            weight=FontWeight.BOLD,
                            style=TextStyle(
                                weight=FontWeight.NORMAL
                            ),
                            spans=[
                                TextSpan(
                                    text=button[1],
                                    style=TextStyle(
                                        size=12,
                                        weight=FontWeight.NORMAL
                                    )
                                )
                            ]
                        ),
                        Icon(Icons.SEND_ROUNDED,color=Colors.GREY_500,visible=False)
                    ]
                )
           )
            self.prompts.append(prompt)
        self.responsive_prompt=ResponsiveRow(
            controls=self.prompts
        )
        self.applogo = Container(
            margin = Margin.only(bottom=250,top=50,left=350),
            content=Text(
                "HEISVED GPT",
                color=Colors.GREY_400,
                weight=FontWeight.BOLD,
                size=40
            )
        )
        self.chat_history = ListView(width=250,height=450,expand=True)
        self.bottom_sheet = Column(
            controls=[
                Divider(thickness=1,height=1,color=Colors.GREY_500),
                Row(
                    controls=[
                        Icon(Icons.ACCOUNT_CIRCLE_ROUNDED,color=Colors.WHITE),
                        Text("Upgrade to Plus",color=Colors.WHITE)
                    ],
                ),
                Row(
                    controls=[
                        Image(
                            src="assets/icon.png",
                            width=25,
                            height=25,

                        )
                    ]
                ),
                Text("Vedline Ochieng",weight=FontWeight.W_300,color=Colors.WHITE)
            ]
        )
        self.action_buttons = Row(
            controls =[
                Container(
                    padding = Padding.only(left=5,top=5,bottom=5,right=10),
                    border = Border.all(1,Colors.GREY_400),
                    border_radius = 10,
                    content=TextButton(
                        content = "New chat",
                        icon = Icons.ADD,
                        icon_color=Colors.WHITE,
                        style = ButtonStyle(
                            color = Colors.WHITE
                        ),
                        on_click=self.new_chat
                    )
                ),
                Container(
                    padding = Padding.symmetric(vertical = 5),
                    border = Border.all(1,Colors.GREY_400),
                    border_radius = 10,
                    content = TextButton(
                        content = "",
                        icon = Icons.VIEW_SIDEBAR_OUTLINED,
                        icon_color = Colors.WHITE,
                        style=ButtonStyle(
                            color = Colors.WHITE
                        ),
                        on_click=self.close_sidebar
                    ),
                    tooltip="Close sidebar",
                )
            ]
        )
        self.text_interface= Container(
            height=620,
            width=1000,
            col = {"lg":10},
            bgcolor = Colors.GREY_900,
            content = Column(
                controls=[self.sidebar,self.applogo,self.responsive_prompt,self.conversations,self.send_stack]
            )
        )
        self.left_navbar = Container(
            bgcolor = Colors.GREY_900,
            padding = 5,
            width= 470,
            height= 620,
            col = {"lg":2},
            content = Column(
                expand = True,
                alignment=MainAxisAlignment.START,
                controls = [self.action_buttons,self.chat_history,self.bottom_sheet],
                # scroll=ScrollMode.ALWAYS
            )
        )
        self.controls = [
            self.left_navbar,
            self.text_interface
        ]
def main(page: Page):
    page.title = "HEISVEDGPT"
    page.bgcolor= PAGE_BG_COLOR
    page.scroll = ScrollMode.HIDDEN
    page.padding = 0
    fletgpt = Navbar()
    page.add(fletgpt)    

run(main)
