import wx
import geocoder

def getHomeWifi(event):
    g = geocoder.ip('me')
    homeLantitude = g.latlng[0]
    homeLongitude = g.latlng[1]
    wx.MessageBox("Accessed Wifi", "", wx.OK | wx.ICON_INFORMATION)
    print("Home Lantitude: " + str(homeLantitude))
    print("Home Longtitude: " + str(homeLongitude))

class VirtualPuppies(wx.Frame):
    def __init__(self):
        super().__init__(parent = None, title="Virtual Puppies", size=(400, 600))

        self.panel = wx.Panel(self)

        self.bg_image = wx.Image("Tomagochi.png", wx.BITMAP_TYPE_PNG)
        self.bg_image = self.bg_image.Scale(400, 575)
        self.bg_bitmap = wx.Bitmap(self.bg_image)

        self.panel.Bind(wx.EVT_PAINT, self.on_paint)

        cursor_image = wx.Image("Strawberrycursor.png", wx.BITMAP_TYPE_PNG)
        cursor_image = cursor_image.Scale(32, 32)

        cursor_image.SetOption(wx.IMAGE_OPTION_CUR_HOTSPOT_X, 0)
        cursor_image.SetOption(wx.IMAGE_OPTION_CUR_HOTSPOT_Y, 0)

        custom_cursor = wx.Cursor(cursor_image)

        self.panel.SetCursor(custom_cursor)

        self.button = wx.Button(self.panel, label="Access Wifi", pos = (147,435), size = (100, 50))
        self.button.Bind(wx.EVT_BUTTON, getHomeWifi)

        self.Show()
    
    def on_paint(self, event):
        dc = wx.PaintDC(self.panel)
        dc.DrawBitmap(self.bg_bitmap, 0, 0, True)

app = wx.App()
frame = VirtualPuppies()
app.MainLoop()
