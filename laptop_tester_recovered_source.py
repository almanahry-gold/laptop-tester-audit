# =============================================================================
# LaptopTester.exe  v1.0.0  --  partially recovered Python source
# =============================================================================
# Source: Abanob-Naom/laptop-tester release v1.0.0, asset LaptopTester.exe
#   sha256 d4c3dd9f5ef272c89b5e417e7cee84ef9d49cc0f8ce8ddbc3fe513efee81783b
# Bundle: PyInstaller, Python 3.12, entry script laptop_tester.pyc (117,501 bytes)
# Method: pyinstxtractor-ng -> marshal load -> Decompyle++ (pycdc) per code object.
#
# HOW COMPLETE THIS IS: the bundle contains 174 Python code objects. pycdc
# produced clean source for 78 of them; the rest hit a Python 3.12 opcode
# (LOAD_FAST_AND_CLEAR, used by comprehensions and some 3.11+ constructs) it
# cannot decompile. Those functions are listed at the end as STUBS with their
# line numbers; their full bytecode disassembly is in dis.txt. No function was
# omitted from the analysis - every one was read either as decompiled source
# or as disassembly.
#
# This is a reading aid, not the original file: docstrings, comments and exact
# formatting are gone, and class bodies are split per method.
# =============================================================================



# ====================================================================
# <module>.resource_path   (line 44)
# ====================================================================
base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
return os.path.join(base, name)


# ====================================================================
# <module>.is_admin   (line 49)
# ====================================================================
try:
    return bool(ctypes.windll.shell32.IsUserAnAdmin())
except Exception:
    return False


# ====================================================================
# <module>._enc   (line 75)
# ====================================================================
return base64.b64encode(script.encode('utf-16-le')).decode()


# ====================================================================
# <module>.run_ps   (line 79)
# ====================================================================
if json_out:
    script = PRE + '$out=@(& {' + script + "}); if($out.Count -eq 0){'[]'}else{ConvertTo-Json -InputObject $out -Compress -Depth 4}"
else:
    script = PRE + script
p = subprocess.run([
    'powershell.exe',
    '-NoProfile',
    '-ExecutionPolicy',
    'Bypass',
    '-EncodedCommand',
    _enc(script)], capture_output = True, timeout = timeout, creationflags = NOWIN)
text = p.stdout.decode('utf-8', 'replace').lstrip('﻿').strip()
if not json_out:
    return text
for line in None(text.splitlines()):
    line = line.strip()
    if not line[:1] in ('[', '{'):
        continue
    d = json.loads(line)
    if isinstance(d, list):
        
        return None(text.splitlines()), d
    
    return None, [
        None(text.splitlines())]
return []
except ValueError:
    continue


# ====================================================================
# <module>.worst   (line 103)
# ====================================================================
for st in ('fail', 'warn', 'ok', 'info'):
    if not st in statuses:
        continue
    
    return ('fail', 'warn', 'ok', 'info'), st
return 'info'


# ====================================================================
# <module>.render_cards   (line 122)
# ====================================================================
for w in parent.winfo_children():
    w.destroy()
for card in cards:
    f = tk.Frame(parent, bg = C['panel'], padx = 16, pady = 12)
    f.pack(fill = 'x', pady = 6)
    top = tk.Frame(f, bg = C['panel'])
    top.pack(fill = 'x')
    tk.Label(top, text = '●', fg = C[card.get('status', 'info')], bg = C['panel'], font = (FONT, 14)).pack(side = 'left')
    tk.Label(top, text = card['title'], fg = C['text'], bg = C['panel'], font = (FONT, 12, 'bold')).pack(side = 'left', padx = 8)
    for k, v in card.get('rows', []):
        r = tk.Frame(f, bg = C['panel'])
        r.pack(fill = 'x', pady = 1)
        tk.Label(r, text = k, width = 20, anchor = 'w', fg = C['muted'], bg = C['panel'], font = (FONT, 10)).pack(side = 'left')
        tk.Label(r, text = s(v), anchor = 'w', fg = C['text'], bg = C['panel'], font = (FONT, 10), justify = 'left', wraplength = 700).pack(side = 'left', fill = 'x')
    if not card.get('note'):
        continue
    tk.Label(f, text = card['note'], anchor = 'w', justify = 'left', fg = C[card.get('status', 'info')], bg = C['panel'], font = (FONT, 10, 'bold'), wraplength = 820).pack(fill = 'x', pady = (8, 0))


# ====================================================================
# <module>.Page.build   (line 204)
# ====================================================================



# ====================================================================
# <module>.Page.on_show   (line 207)
# ====================================================================



# ====================================================================
# <module>.Page.on_hide   (line 210)
# ====================================================================



# ====================================================================
# <module>.Page.add_btn   (line 213)
# ====================================================================
b = Btn(self.actions, text, cmd, color)
b.pack(side = 'left', padx = (0, 10))
return b


# ====================================================================
# <module>.SystemPage.build   (line 254)
# ====================================================================
self.box.destroy()
(self.box, self.cv) = make_scrollable(self)
self.loaded = False
self.text = ''
self.add_btn('Read system info', self.run)
self.add_btn('Copy all', self.copy, C['panel2'])


# ====================================================================
# <module>.SystemPage.on_hide   (line 268)
# ====================================================================
self.app.unbind_all('<MouseWheel>')


# ====================================================================
# <module>.SystemPage.run   (line 271)
# ====================================================================
render_cards(self.box, [
    dict(title = 'Reading system information…', status = 'info')])
self.app.bg((lambda : run_ps(PS_SYS, timeout = 90)), self.done)


# ====================================================================
# <module>.SystemPage.run.<lambda>   (line 273)
# ====================================================================
return run_ps(PS_SYS, timeout = 90)


# ====================================================================
# <module>.SystemPage.copy   (line 319)
# ====================================================================
self.app.clipboard_clear()
self.app.clipboard_append(self.text)


# ====================================================================
# <module>.BatteryPage.build   (line 350)
# ====================================================================
self.add_btn('Check battery', self.run)
self.add_btn('Open full battery report (HTML)', self.report, C['panel2'])


# ====================================================================
# <module>.BatteryPage.run   (line 354)
# ====================================================================
render_cards(self.box, [
    dict(title = 'Reading battery data…', status = 'info')])
self.app.bg((lambda : run_ps(PS_BATT)), self.done)


# ====================================================================
# <module>.BatteryPage.run.<lambda>   (line 356)
# ====================================================================
return run_ps(PS_BATT)


# ====================================================================
# <module>.K   (line 422)
# ====================================================================
if not kid:
    kid
return (label, label.lower(), w)


# ====================================================================
# <module>.KeyboardTester.draw_key   (line 514)
# ====================================================================
rect = self.cv.create_rectangle(x, y, x + w, y + h, fill = C['panel'], outline = C['panel2'], width = 2)
self.cv.create_text(x + w / 2, y + h / 2, text = label, fill = C['text'], font = (FONT, 10, 'bold'))
self.items[kid] = rect
self.labels[kid] = label if kid[0] != 'n' or kid in ('numlock',) else 'Num ' + label


# ====================================================================
# <module>.KeyboardTester.key_of   (line 520)
# ====================================================================
if e.keysym in MOD:
    return MOD[e.keysym]
if None.keysym in KP:
    return KP[e.keysym]
return None.get(e.keycode)


# ====================================================================
# <module>.KeyboardTester.down   (line 528)
# ====================================================================
k = self.key_of(e)
if k in self.items:
    self.cv.itemconfig(self.items[k], fill = C['accent'])
    self.tested.add(k)
    self.update_counter()
return 'break'


# ====================================================================
# <module>.KeyboardTester.up   (line 536)
# ====================================================================
k = self.key_of(e)
if k in self.items:
    self.cv.itemconfig(self.items[k], fill = C['ok'])
return 'break'


# ====================================================================
# <module>.KeyboardTester.update_counter   (line 542)
# ====================================================================
self.counter.configure(text = '%d / %d keys tested' % (len(self.tested), len(self.items)))


# ====================================================================
# <module>.KeyboardTester.reset   (line 545)
# ====================================================================
self.tested.clear()
for rect in self.items.values():
    self.cv.itemconfig(rect, fill = C['panel'])
self.update_counter()
self.focus_force()


# ====================================================================
# <module>.KeyboardPage.finish   (line 568)
# ====================================================================
kind = 'Full keyboard' if full else 'Keyboard'
if not missing:
    (st, note) = ('ok', 'All keys work ✔')
else:
    note = 'Keys not responding or not tested: ' + ', '.join(missing)
    st = 'fail'
self.app.mark(self.name, st, '%s: %d/%d keys OK' % (kind, total - len(missing), total))
render_cards(self.box, [
    dict(title = kind + ' result', status = st, rows = [
        ('Keys tested', '%d / %d' % (total - len(missing), total))], note = note)])


# ====================================================================
# <module>.TouchpadPage.on_show   (line 632)
# ====================================================================
if not self.loaded:
    self.loaded = True
    self.app.bg((lambda : run_ps(PS_POINTERS)), self.got_devices)
    return None


# ====================================================================
# <module>.TouchpadPage.on_show.<lambda>   (line 635)
# ====================================================================
return run_ps(PS_POINTERS)


# ====================================================================
# <module>.TouchpadPage.reset   (line 641)
# ====================================================================
(self.done, self.corners, self.moves, self.drag_dist, self.last) = (set(), set(), 0, 0, None)
for k in self.corner_ids:
    self.cv.itemconfig(self.corner_ids[k], fill = C['panel2'])
self.cv.delete('trail')
for w in self.result.winfo_children():
    w.destroy()
self.refresh()


# ====================================================================
# <module>.TouchpadPage.refresh   (line 650)
# ====================================================================
for key, title in self.CHECKS:
    ok = key in self.done
    if key == 'corners':
        title = 'All 4 corners (%d/4)' % len(self.corners)
    self.labels[key].configure(text = '✔ ' if ok else '○ ' + title, fg = C['ok'] if ok else C['muted'])


# ====================================================================
# <module>.TouchpadPage.check   (line 657)
# ====================================================================
if key not in self.done:
    self.done.add(key)
    self.refresh()
    return None


# ====================================================================
# <module>.TouchpadPage.on_motion   (line 662)
# ====================================================================
if self.moves >= 40:
    self.check('move')
for x0, y0, x1, y1 in self.corner_boxes.items():
    if  <= x0, e.x:
        if not x0, e.x <= x1:
            continue
        
        if  <= y0, e.y:
            if not y0, e.y <= y1:
                continue
            
            if not k not in self.corners:
                continue
    self.corners.add(k)
    self.cv.itemconfig(self.corner_ids[k], fill = C['ok'])
    self.refresh()
if len(self.corners) == 4:
    self.check('corners')
    return None


# ====================================================================
# <module>.TouchpadPage.start_drag   (line 674)
# ====================================================================
self.last = (e.x, e.y)


# ====================================================================
# <module>.TouchpadPage.on_drag   (line 677)
# ====================================================================
if self.last:
    self.cv.create_line(self.last[0], self.last[1], e.x, e.y, fill = C['accent'], width = 3, tags = 'trail')
    if self.drag_dist > 200:
        self.check('drag')
(e.x, e.y, self.last) = self, self.drag_dist += math.hypot(e.x - self.last[0], e.y - self.last[1]), .drag_dist


# ====================================================================
# <module>.DiskPage.build   (line 713)
# ====================================================================
self.add_btn('Check drives', self.run)


# ====================================================================
# <module>.DiskPage.run   (line 716)
# ====================================================================
render_cards(self.box, [
    dict(title = 'Reading drive data…', status = 'info')])
self.app.bg((lambda : run_ps(PS_DISK)), self.done)


# ====================================================================
# <module>.DiskPage.run.<lambda>   (line 718)
# ====================================================================
return run_ps(PS_DISK)


# ====================================================================
# <module>.CamWindow.loop   (line 789)
# ====================================================================
if not self.running:
    return None
(ok, frame) = self.cap.read()
if ok:
    img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).resize((640, 480))
    ph = ImageTk.PhotoImage(img)
    self.lbl.configure(image = ph, text = '', width = 640, height = 480)
    self.lbl.image = ph
else:
    self.lbl.configure(image = '', text = 'No video from camera', width = 80, height = 24)
self.after(30, self.loop)


# ====================================================================
# <module>.CameraPage.build   (line 817)
# ====================================================================
self.add_btn('Open camera', self.run)


# ====================================================================
# <module>.CameraPage.run   (line 820)
# ====================================================================
render_cards(self.box, [
    dict(title = 'Looking for camera…', status = 'info')])
self.app.bg((lambda : run_ps(PS_CAM)), self.detected)


# ====================================================================
# <module>.CameraPage.run.<lambda>   (line 822)
# ====================================================================
return run_ps(PS_CAM)


# ====================================================================
# <module>.CameraPage.verdict   (line 843)
# ====================================================================
self.app.mark(self.name, 'ok' if ok else 'fail', 'Camera is OK' if ok else 'Camera NOT OK')
render_cards(self.box, [
    dict(title = 'Camera is OK' if ok else 'Camera is NOT OK', status = 'ok' if ok else 'fail', note = 'Camera works ✔' if ok else 'Camera does not work ✖')])


# ====================================================================
# <module>.make_wav   (line 854)
# ====================================================================
sr = 44100
frames = bytearray()
for freq, left, right in ((440, 1, 0), (660, 0, 1), (880, 1, 1)):
    n = int(sr * 0.8)
    for i in range(n):
        env = min(1, i / 2000, (n - i) / 2000)
        v = int(20000 * env * math.sin(2 * math.pi * freq * i / sr))
        frames += struct.pack('<hh', v * left, v * right)
    frames += b'\x00' * 4 * int(sr * 0.15)
buf = io.BytesIO()
w = wave.open(buf, 'wb')
w.setnchannels(2)
w.setsampwidth(2)
w.setframerate(sr)
w.writeframes(bytes(frames))
w.close()
return buf.getvalue()


# ====================================================================
# <module>.AudioPage.build   (line 878)
# ====================================================================
self.wav = None
self.add_btn('▶ Play test sound', self.play)
self.verdict_row = tk.Frame(self.box, bg = C['bg'])
self.verdict_row.pack(anchor = 'w', pady = 10)


# ====================================================================
# <module>.AudioPage.verdict   (line 900)
# ====================================================================
self.app.mark(self.name, 'ok' if ok else 'fail', 'Speaker is OK' if ok else 'Speaker NOT OK')
for w in self.verdict_row.winfo_children():
    w.destroy()
tk.Label(self.verdict_row, text = 'Speaker is OK ✔' if ok else 'Speaker is NOT OK ✖', bg = C['bg'], fg = C['ok'] if ok else C['fail'], font = (FONT, 14, 'bold')).pack(anchor = 'w')


# ====================================================================
# <module>.set_brightness   (line 935)
# ====================================================================
try:
    run_ps('Get-CimInstance -Namespace root/WMI -ClassName WmiMonitorBrightnessMethods | Invoke-CimMethod -MethodName WmiSetBrightness -Arguments @{Timeout=1;Brightness=%d}' % level, json_out = False, timeout = 20)
    return None
except Exception:
    return None


# ====================================================================
# <module>.get_brightness   (line 944)
# ====================================================================
try:
    t = run_ps(PS_GET_BRIGHT, json_out = False, timeout = 20)
    return int(t.strip().splitlines()[-1])
except Exception:
    return None


# ====================================================================
# <module>.DisplayPage.build   (line 1010)
# ====================================================================
self.info = None
self.add_btn('▶ Start screen test', self.start)
self.info_box = tk.Frame(self.box, bg = C['bg'])
self.info_box.pack(fill = 'x')
self.res_box = tk.Frame(self.box, bg = C['bg'])
self.res_box.pack(fill = 'x')


# ====================================================================
# <module>.DisplayPage.on_show.<lambda>   (line 1021)
# ====================================================================
return run_ps(PS_DISPLAY)


# ====================================================================
# <module>.DisplayPage.got_info   (line 1023)
# ====================================================================
if not res:
    res
self.info = []
cards = []
for m in self.info:
    if not m.get('Panel'):
        m.get('Panel')
        if not m.get('Maker'):
            m.get('Maker')
        if not m.get('Product'):
            m.get('Product')
        if not '' + '':
            '' + ''
    code = 'Unknown'
    made = f'''week {m.get('Week')!s} / {m.get('Year')!s}''' if m.get('Year') else 'Not reported'
    if not m.get('Laptop'):
        m.get('Laptop')
    if not m.get('Maker'):
        m.get('Maker')
    if not m.get('Product'):
        m.get('Product')
    if not s(m.get('BiosYear')):
        s(m.get('BiosYear'))
    if not m.get('Gpu'):
        m.get('Gpu')
    cards.append(dict(title = 'Screen: ' + code, status = 'info', rows = [
        ('Laptop model', '?'),
        ('Panel maker / code', f'''{'?'!s} / {'?'!s}'''),
        ('Panel made', made),
        ('Laptop BIOS year', '?'),
        ('Graphics', '?')]))
if not cards:
    cards = [
        dict(title = 'Could not read screen info', status = 'warn')]
render_cards(self.info_box, cards)


# ====================================================================
# <module>.DisplayPage.start   (line 1040)
# ====================================================================
ScreenTest(self.app, self.ask)


# ====================================================================
# <module>.DisplayPage.ask   (line 1043)
# ====================================================================
verdict_dialog(self.app, 'Dead pixel check', 'Did you see any white or black dots that stayed fixed on the screen?', 'No dots — Screen OK', 'I saw white/black dots', self.verdict)


# ====================================================================
# <module>.DisplayPage.verdict   (line 1048)
# ====================================================================
self.app.mark(self.name, 'ok' if ok else 'fail', 'No dead pixels' if ok else 'Dead pixels found')
render_cards(self.res_box, [
    dict(title = 'No dots — Screen OK' if ok else 'Dead pixels found', status = 'ok' if ok else 'fail', note = 'Screen looks good ✔' if ok else 'Dead / stuck pixels found ✖')])


# ====================================================================
# <module>.UsbPage.build   (line 1082)
# ====================================================================
self.proc = None
self.known = { }
self.first = True
self.ports = []
self.last_port = None
self.last_time = 0
self.log = []
self.btn = self.add_btn('▶ Start USB test', self.toggle)
self.add_btn('+ Add port', self.add_port, C['panel2'])
self.base_lbl = tk.Label(self.box, bg = C['bg'], fg = C['muted'], font = (FONT, 9), anchor = 'w', justify = 'left', wraplength = 860)
self.base_lbl.pack(fill = 'x')
self.ports_box = tk.Frame(self.box, bg = C['bg'])
self.ports_box.pack(fill = 'x', pady = 6)
self.log_lbl = tk.Label(self.box, bg = C['bg'], fg = C['muted'], font = (FONT, 9), anchor = 'w', justify = 'left', wraplength = 860)
self.log_lbl.pack(fill = 'x')
for _ in range(3):
    self.ports.append(dict(armed = False, done = False, devs = []))
self.ports[0]['armed'] = True
self.render()


# ====================================================================
# <module>.UsbPage.add_port   (line 1105)
# ====================================================================
self.ports.append(dict(armed = False, done = False, devs = []))
self.render()


# ====================================================================
# <module>.UsbPage.toggle   (line 1109)
# ====================================================================
if self.proc:
    self.stop()
    return None
self.first = True
self.known = { }
self.proc = subprocess.Popen([
    'powershell.exe',
    '-NoProfile',
    '-ExecutionPolicy',
    'Bypass',
    '-EncodedCommand',
    _enc(PRE + PS_USB_LOOP)], stdout = subprocess.PIPE, stderr = subprocess.DEVNULL, creationflags = NOWIN)
threading.Thread(target = self.reader, args = (self.proc,), daemon = True).start()
self.btn.configure(text = '■ Stop USB test', bg = C['fail'])
self.btn._c = C['fail']
self.base_lbl.configure(text = 'Reading connected USB devices…')


# ====================================================================
# <module>.UsbPage.stop   (line 1124)
# ====================================================================
if self.proc:
    
    try:
        self.proc.terminate()
        self.proc = None
        self.btn.configure(text = '▶ Start USB test', bg = C['accent'])
        self.btn._c = C['accent']
        return None
    except Exception:
        continue


# ====================================================================
# <module>.UsbPage.reader   (line 1134)
# ====================================================================
for raw in proc.stdout:
    line = raw.decode('utf-8', 'replace').lstrip('﻿').strip()
    if not line[:1] == '[':
        continue
    devs = json.loads(line)
    self.app.after(0, self.on_snap, devs)
return None
except ValueError:
    continue


# ====================================================================
# <module>.UsbPage.arm   (line 1184)
# ====================================================================
p = self.ports[idx]
for q in self.ports:
    q['armed'] = False
p['armed'] = True
p['done'] = False
p['devs'] = []
self.last_port = None
self.render()


# ====================================================================
# <module>.netsh_field   (line 1249)
# ====================================================================
m = re.search('^\\s*%s\\s*:\\s*(.+?)\\s*$' % key, text, re.M | re.I)
if m:
    return m.group(1)


# ====================================================================
# <module>.WifiPage.build   (line 1258)
# ====================================================================
self.add_btn('Check Wi-Fi / WAN card', self.run)


# ====================================================================
# <module>.WifiPage.run   (line 1261)
# ====================================================================
render_cards(self.box, [
    dict(title = 'Checking…', status = 'info')])
self.app.bg((lambda : run_ps(PS_WIFI)), self.done)


# ====================================================================
# <module>.WifiPage.run.<lambda>   (line 1263)
# ====================================================================
return run_ps(PS_WIFI)


# ====================================================================
# <module>.LanPage   (line 1296)
# ====================================================================
name = 'LAN'
desc = 'Looks for the wired Ethernet card. If one exists, plug in a LAN cable and press Re-check to confirm it works.'

def build(self):
    self.add_btn('Check LAN card', self.run)
    self.add_btn('Re-check', self.run, C['panel2'])


def run(self):
    render_cards(self.box, [
        dict(title = 'Checking…', status = 'info')])
    self.app.bg((lambda : run_ps(PS_LAN)), self.done)


def done(self, res, err):
    sts = []
    cards = []
    if not res:
        res
    for d in []:
        (st, note) = STATUS_NOTE.get(d.get('Status'), ('warn', 'Status: ' + s(d.get('Status'))))
        if d.get('Status') == 'Disconnected':
            note = 'Card found but no cable connected. Plug in a LAN cable and press Re-check.'
        cards.append(dict(title = 'LAN card — ' + d.get('Name', ''), status = st, note = note, rows = [
            ('Adapter', d.get('Desc', '')),
            ('Status', d.get('Status', '')),
            ('Link speed', d.get('Speed', '')),
            ('MAC', d.get('Mac', ''))]))
        sts.append(st)
    if not cards:
        cards = [
            dict(title = 'No LAN card found', status = 'info', note = 'This device has no wired LAN card.')]
        sts = [
            'info']
    self.app.mark(self.name, worst(sts), 'no LAN card' if sts == [
        'info'] else '%d card(s)' % len(sts))
    render_cards(self.box, cards)


# ====================================================================
# <module>.LanPage.build   (line 1300)
# ====================================================================
self.add_btn('Check LAN card', self.run)
self.add_btn('Re-check', self.run, C['panel2'])


# ====================================================================
# <module>.LanPage.run   (line 1304)
# ====================================================================
render_cards(self.box, [
    dict(title = 'Checking…', status = 'info')])
self.app.bg((lambda : run_ps(PS_LAN)), self.done)


# ====================================================================
# <module>.LanPage.run.<lambda>   (line 1306)
# ====================================================================
return run_ps(PS_LAN)


# ====================================================================
# <module>.LanPage.done   (line 1308)
# ====================================================================
sts = []
cards = []
if not res:
    res
for d in []:
    (st, note) = STATUS_NOTE.get(d.get('Status'), ('warn', 'Status: ' + s(d.get('Status'))))
    if d.get('Status') == 'Disconnected':
        note = 'Card found but no cable connected. Plug in a LAN cable and press Re-check.'
    cards.append(dict(title = 'LAN card — ' + d.get('Name', ''), status = st, note = note, rows = [
        ('Adapter', d.get('Desc', '')),
        ('Status', d.get('Status', '')),
        ('Link speed', d.get('Speed', '')),
        ('MAC', d.get('Mac', ''))]))
    sts.append(st)
if not cards:
    cards = [
        dict(title = 'No LAN card found', status = 'info', note = 'This device has no wired LAN card.')]
    sts = [
        'info']
self.app.mark(self.name, worst(sts), 'no LAN card' if sts == [
    'info'] else '%d card(s)' % len(sts))
render_cards(self.box, cards)


# ====================================================================
# <module>.SummaryPage.build   (line 1333)
# ====================================================================
self.add_btn('Copy report', self.copy, C['panel2'])
self.txt = tk.Label(self.box, bg = C['bg'], fg = C['text'], font = (FONT, 11), anchor = 'w', justify = 'left')
self.txt.pack(fill = 'x')


# ====================================================================
# <module>.SummaryPage.on_show   (line 1346)
# ====================================================================
self.txt.configure(text = '\n\n'.join(self.lines()))


# ====================================================================
# <module>.SummaryPage.copy   (line 1349)
# ====================================================================
self.app.clipboard_clear()
self.app.clipboard_append('\n'.join(self.lines()))


# ====================================================================
# <module>.HelpPage.build   (line 1443)
# ====================================================================
self.box.destroy()
(self.box, self.cv) = make_scrollable(self)
render_cards(self.box, HELP_CARDS)


# ====================================================================
# <module>.HelpPage.on_hide   (line 1451)
# ====================================================================
self.app.unbind_all('<MouseWheel>')


# ====================================================================
# <module>.AboutPage.copy   (line 1477)
# ====================================================================
self.app.clipboard_clear()
self.app.clipboard_append(self.text)


# ====================================================================
# <module>.App.new_method   (line 1530)
# ====================================================================
tk.Label(side, text = '💻 Laptop Tester v1', bg = C['side'], fg = C['text'], font = (FONT, 11, 'bold')).pack(anchor = 'w', padx = 15, pady = (22, 14))


# ====================================================================
# <module>.App.show   (line 1534)
# ====================================================================
if self.current:
    self.pages[self.current].on_hide()
    self.pages[self.current].pack_forget()
    for w in self.nav[self.current]:
        w.configure(bg = C['side'])
self.current = name
for w in self.nav[name]:
    w.configure(bg = C['panel2'])
self.pages[name].pack(fill = 'both', expand = True)
self.pages[name].on_show()


# ====================================================================
# <module>.App.mark   (line 1546)
# ====================================================================
self.results[name] = (status, note)
self.nav[name][1].configure(fg = C[status])


# ====================================================================
# <module>.App.on_close   (line 1559)
# ====================================================================
usb = self.pages.get('USB')
if usb:
    usb.stop()
self.destroy()


# =============================================================================
# NOT DECOMPILED (bytecode only; read as disassembly in dis.txt)
# =============================================================================
#   line 1     <module>
#   line 56    <module>.lighten
#   line 58    <module>.lighten.<genexpr>
#   line 61    <module>.s
#   line 65    <module>.aslist
#   line 110   <module>.Btn
#   line 111   <module>.Btn.__init__
#   line 118   <module>.Btn.__init__.<lambda>
#   line 119   <module>.Btn.__init__.<lambda>
#   line 146   <module>.make_scrollable
#   line 153   <module>.make_scrollable.<lambda>
#   line 154   <module>.make_scrollable.<lambda>
#   line 161   <module>.verdict_dialog
#   line 172   <module>.verdict_dialog.done
#   line 176   <module>.verdict_dialog.<lambda>
#   line 177   <module>.verdict_dialog.<lambda>
#   line 187   <module>.Page
#   line 191   <module>.Page.__init__
#   line 250   <module>.SystemPage
#   line 262   <module>.SystemPage.on_show
#   line 263   <module>.SystemPage.on_show.<lambda>
#   line 275   <module>.SystemPage.done
#   line 314   <module>.SystemPage.done.<genexpr>
#   line 315   <module>.SystemPage.done.<genexpr>.<genexpr>
#   line 346   <module>.BatteryPage
#   line 358   <module>.BatteryPage.done
#   line 400   <module>.BatteryPage.report
#   line 403   <module>.BatteryPage.report.work
#   line 408   <module>.BatteryPage.report.done
#   line 469   <module>.KeyboardTester
#   line 470   <module>.KeyboardTester.__init__
#   line 552   <module>.KeyboardTester.finish
#   line 558   <module>.KeyboardPage
#   line 564   <module>.KeyboardPage.build
#   line 565   <module>.KeyboardPage.build.<lambda>
#   line 566   <module>.KeyboardPage.build.<lambda>
#   line 587   <module>.TouchpadPage
#   line 597   <module>.TouchpadPage.build
#   line 614   <module>.TouchpadPage.build.<lambda>
#   line 615   <module>.TouchpadPage.build.<lambda>
#   line 616   <module>.TouchpadPage.build.<lambda>
#   line 618   <module>.TouchpadPage.build.<lambda>
#   line 637   <module>.TouchpadPage.got_devices
#   line 685   <module>.TouchpadPage.finish
#   line 709   <module>.DiskPage
#   line 720   <module>.DiskPage.done
#   line 772   <module>.CamWindow
#   line 773   <module>.CamWindow.__init__
#   line 783   <module>.CamWindow.__init__.<lambda>
#   line 784   <module>.CamWindow.__init__.<lambda>
#   line 785   <module>.CamWindow.__init__.<lambda>
#   line 802   <module>.CamWindow.finish
#   line 813   <module>.CameraPage
#   line 824   <module>.CameraPage.detected
#   line 874   <module>.AudioPage
#   line 884   <module>.AudioPage.play
#   line 897   <module>.AudioPage.play.<lambda>
#   line 898   <module>.AudioPage.play.<lambda>
#   line 952   <module>.ScreenTest
#   line 963   <module>.ScreenTest.__init__
#   line 976   <module>.ScreenTest.__init__.<lambda>
#   line 977   <module>.ScreenTest.__init__.<lambda>
#   line 981   <module>.ScreenTest.next
#   line 992   <module>.ScreenTest.next.<lambda>
#   line 998   <module>.ScreenTest.finish
#   line 1005  <module>.DisplayPage
#   line 1018  <module>.DisplayPage.on_show
#   line 1077  <module>.UsbPage
#   line 1144  <module>.UsbPage.on_snap
#   line 1165  <module>.UsbPage.on_snap.<genexpr>
#   line 1166  <module>.UsbPage.on_snap.<genexpr>
#   line 1175  <module>.UsbPage.on_snap.<genexpr>
#   line 1179  <module>.UsbPage.on_snap.<genexpr>
#   line 1194  <module>.UsbPage.render
#   line 1201  <module>.UsbPage.render.<genexpr>
#   line 1217  <module>.UsbPage.render.<lambda>
#   line 1254  <module>.WifiPage
#   line 1265  <module>.WifiPage.done
#   line 1267  <module>.WifiPage.done.<genexpr>
#   line 1329  <module>.SummaryPage
#   line 1338  <module>.SummaryPage.lines
#   line 1439  <module>.HelpPage
#   line 1448  <module>.HelpPage.on_show
#   line 1449  <module>.HelpPage.on_show.<lambda>
#   line 1455  <module>.AboutPage
#   line 1459  <module>.AboutPage.on_show
#   line 1461  <module>.AboutPage.on_show.<genexpr>
#   line 1473  <module>.AboutPage.on_show.<genexpr>
#   line 1474  <module>.AboutPage.on_show.<genexpr>.<genexpr>
#   line 1486  <module>.App
#   line 1487  <module>.App.__init__
#   line 1524  <module>.App.__init__.<lambda>
#   line 1550  <module>.App.bg
#   line 1551  <module>.App.bg.run
#   line 1556  <module>.App.bg.run.<lambda>
#   line 1574  <module>.<genexpr>
