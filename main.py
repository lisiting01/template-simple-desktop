import flet as ft

def main(page: ft.Page):
    page.title = "我的桌面应用"
    page.window.width = 800
    page.window.height = 600
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.padding = 20

    count = 0
    count_text = ft.Text(value=f"点击次数: {count}", size=32, weight=ft.FontWeight.BOLD)

    def on_click(e):
        nonlocal count
        count += 1
        count_text.value = f"点击次数: {count}"
        page.update()

    def on_reset(e):
        nonlocal count
        count = 0
        count_text.value = f"点击次数: {count}"
        page.update()

    page.add(
        ft.Column([
            ft.Text("欢迎使用 AI LaunchPad 桌面应用模板", size=24, color=ft.Colors.BLUE_700),
            ft.Divider(height=20),
            ft.Container(count_text, alignment=ft.alignment.center, padding=40, bgcolor=ft.Colors.BLUE_50, border_radius=10),
            ft.Row([
                ft.ElevatedButton("点击计数", icon=ft.Icons.ADD, on_click=on_click),
                ft.OutlinedButton("重置", icon=ft.Icons.REFRESH, on_click=on_reset),
            ], alignment=ft.MainAxisAlignment.CENTER, spacing=20),
            ft.Divider(height=40),
            ft.Text("提示：这是一个示例应用，你可以在此基础上开发你的桌面程序", size=14, color=ft.Colors.GREY_600),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=20)
    )

if __name__ == "__main__":
    ft.app(target=main)
