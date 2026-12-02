import base64
import hashlib
from kivy.app import App
from kivy.core.clipboard import Clipboard
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#121212")


class CryptoApp(App):

  def build(self):
    self.title = "Cong Cu Ma Hoa"
    layout = BoxLayout(orientation="vertical", padding=30, spacing=15)

    layout.add_widget(
        Label(
            text="CÔNG CỤ XỬ LÝ VĂN BẢN",
            font_size="20sp",
            bold=True,
            color=get_color_from_hex("#00E676"),
            size_hint_y=0.1,
        )
    )

    self.o_nhap = TextInput(
        hint_text="Nhập văn bản hoặc mật khẩu...",
        multiline=False,
        font_size="18sp",
        background_color=get_color_from_hex("#1E1E1E"),
        foreground_color=(1, 1, 1, 1),
        cursor_color=(1, 1, 1, 1),
        padding=[15, 15],
        size_hint_y=0.12,
    )
    layout.add_widget(self.o_nhap)

    btn_b64_enc = Button(
        text="Mã hóa Base64",
        font_size="17sp",
        bold=True,
        background_normal="",
        background_color=get_color_from_hex("#2979FF"),
        size_hint_y=0.1,
    )
    btn_b64_enc.bind(on_press=self.ma_hoa_base64)
    layout.add_widget(btn_b64_enc)

    btn_b64_dec = Button(
        text="Giải mã Base64",
        font_size="17sp",
        bold=True,
        background_normal="",
        background_color=get_color_from_hex("#00B0FF"),
        size_hint_y=0.1,
    )
    btn_b64_dec.bind(on_press=self.giai_ma_base64)
    layout.add_widget(btn_b64_dec)

    btn_sha = Button(
        text="Tạo mã băm SHA-256",
        font_size="17sp",
        bold=True,
        background_normal="",
        background_color=get_color_from_hex("#651FFF"),
        size_hint_y=0.1,
    )
    btn_sha.bind(on_press=self.tao_sha256)
    layout.add_widget(btn_sha)

    self.o_ket_qua = TextInput(
        hint_text="Kết quả sẽ hiển thị tại đây...",
        readonly=True,
        multiline=True,
        font_size="16sp",
        background_color=get_color_from_hex("#1E1E1E"),
        foreground_color=get_color_from_hex("#00E676"),
        padding=[15, 15],
        size_hint_y=0.3,
    )
    layout.add_widget(self.o_ket_qua)

    hang_phu = BoxLayout(orientation="horizontal", spacing=15, size_hint_y=0.11)

    btn_copy = Button(
        text="Sao chép",
        font_size="17sp",
        bold=True,
        background_normal="",
        background_color=get_color_from_hex("#00C853"),
    )
    btn_copy.bind(on_press=self.sao_chep)
    hang_phu.add_widget(btn_copy)

    btn_clear = Button(
        text="Xóa trắng",
        font_size="17sp",
        bold=True,
        background_normal="",
        background_color=get_color_from_hex("#D50000"),
    )
    btn_clear.bind(on_press=self.xoa_tat_ca)
    hang_phu.add_widget(btn_clear)

    layout.add_widget(hang_phu)

    self.trang_thai = Label(
        text="Sẵn sàng",
        font_size="14sp",
        color=get_color_from_hex("#B0BEC5"),
        size_hint_y=0.07,
    )
    layout.add_widget(self.trang_thai)

    return layout

  def ma_hoa_base64(self, instance):
    text = self.o_nhap.text.strip()
    if not text:
      self.trang_thai.text = "Vui lòng nhập nội dung trước!"
      return
    self.o_ket_qua.text = base64.b64encode(text.encode("utf-8")).decode("utf-8")
    self.trang_thai.text = "Đã mã hóa Base64"

  def giai_ma_base64(self, instance):
    text = self.o_nhap.text.strip()
    if not text:
      self.trang_thai.text = "Vui lòng nhập chuỗi Base64!"
      return
    try:
      self.o_ket_qua.text = base64.b64decode(text.encode("utf-8")).decode(
          "utf-8"
      )
      self.trang_thai.text = "Đã giải mã Base64"
    except Exception:
      self.trang_thai.text = "Lỗi: Chuỗi không đúng chuẩn Base64!"

  def tao_sha256(self, instance):
    text = self.o_nhap.text.strip()
    if not text:
      self.trang_thai.text = "Vui lòng nhập nội dung cần băm!"
      return
    self.o_ket_qua.text = hashlib.sha256(text.encode("utf-8")).hexdigest()
    self.trang_thai.text = "Đã tạo mã băm SHA-256"

  def sao_chep(self, instance):
    if not self.o_ket_qua.text:
      self.trang_thai.text = "Chưa có kết quả để sao chép"
      return
    Clipboard.copy(self.o_ket_qua.text)
    self.trang_thai.text = "Đã sao chép vào bộ nhớ tạm!"

  def xoa_tat_ca(self, instance):
    self.o_nhap.text = ""
    self.o_ket_qua.text = ""
    self.trang_thai.text = "Đã xóa trắng"


if __name__ == "__main__":
  CryptoApp().run()
