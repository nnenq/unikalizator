import cairo
W,H=1280,720
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s)
bg=cairo.ImageSurface.create_from_png('rifb.png'); c.set_source_surface(bg,0,0); c.paint()
g0=cairo.LinearGradient(0,0,W,0); g0.add_color_stop_rgba(0,0,0,0,0.85); g0.add_color_stop_rgba(0.6,0,0,0,0.35); g0.add_color_stop_rgba(1,0,0,0,0.1); c.set_source(g0); c.paint()
def T(t,x,y,sz,col):
    c.select_font_face('Bebas Neue'); c.set_font_size(sz); c.move_to(x+4,y+4); c.set_source_rgba(0,0,0,0.85); c.show_text(t)
    c.move_to(x,y); c.set_source_rgb(*col); c.show_text(t)
T('24 HOURS',50,230,170,(0.96,0.94,0.9))
T('IN MAX SECURITY',50,400,128,(0.86,0.12,0.1))
c.set_source_rgb(0.86,0.12,0.1); c.rectangle(50,440,620,8); c.fill()
T('WHAT NOBODY TELLS YOU',54,540,72,(0.95,0.75,0.3))
s.write_to_png('thb.png')
