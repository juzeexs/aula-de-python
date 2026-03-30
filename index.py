import tkinter as tk
from tkinter import ttk, messagebox
import random
import time

# ─── CORES E FONTES ───────────────────────────────────────────────────────────
BG       = "#0d0a06"
PANEL    = "#1a1208"
PANEL2   = "#241a0d"
BORDER   = "#4a3010"
GOLD     = "#c9922a"
GOLD_L   = "#f0c060"
TEXT     = "#e8d5a0"
MUTED    = "#9a8060"
RED      = "#c0302a"
GREEN    = "#2a8040"
BLUE     = "#2060c0"
HP_C     = "#e03030"
MP_C     = "#3080e0"
XP_C     = "#50b030"
COMBAT   = "#f09060"
LOOT_C   = "#f0c060"
INFO_C   = "#80b0e0"
HEAL_C   = "#60d080"

FONT_TITLE  = ("Georgia", 16, "bold")
FONT_SUB    = ("Georgia", 12, "bold")
FONT_BODY   = ("Georgia", 11)
FONT_SMALL  = ("Georgia", 10)
FONT_LOG    = ("Consolas", 10)
FONT_BTN    = ("Georgia", 11)

# ─── DADOS DO JOGO ────────────────────────────────────────────────────────────
ROOMS = [
    {"id":0,  "name":"Entrada da Caverna",    "art":"🗺",  "desc":"Você está na entrada sombria das Cavernas de Maldrath. O ar frio e úmido sopra das profundezas. Tochas crepitam nas paredes de pedra.",                                  "exits":[1,5],  "event":"none",   "enemy":None},
    {"id":1,  "name":"Corredor Sombrio",       "art":"🕯",  "desc":"Um longo corredor de pedra negra. Marcas de garras nas paredes. O chão está úmido e escorregadio.",                                                                       "exits":[0,2,6],"event":"enemy",  "enemy":"goblin"},
    {"id":2,  "name":"Câmara do Tesouro",      "art":"💎",  "desc":"Uma pequena câmara com baús antigos. Algo brilha no canto. Um esqueleto guarda o local há séculos.",                                                                      "exits":[1,3],  "event":"enemy",  "enemy":"esqueleto"},
    {"id":3,  "name":"Poço das Trevas",        "art":"🌑",  "desc":"Um poço sem fundo no centro da sala. Sussurros sobem das profundezas. Um portal mágico pulsa na parede norte.",                                                           "exits":[2,4],  "event":"magic",  "enemy":None},
    {"id":4,  "name":"Salão do Rei Morto",     "art":"👑",  "desc":"O salão do antigo rei Maldrath. Seu trono de ossos domina o centro. A batalha final se aproxima!",                                                                       "exits":[3],    "event":"boss",   "enemy":"maldrath"},
    {"id":5,  "name":"Capelinha Sagrada",      "art":"⛪",  "desc":"Uma pequena capelinha esquecida. Uma estátua de pedra emana luz suave e reconfortante. Você sente suas forças se renovando.",                                             "exits":[0,10], "event":"heal",   "enemy":None},
    {"id":6,  "name":"Laboratório Sombrio",    "art":"⚗",  "desc":"Bancadas com poções e pergaminhos. Um alquimista morto-vivo ainda experimenta seus elixires macabros.",                                                                   "exits":[1,7],  "event":"enemy",  "enemy":"alquimista"},
    {"id":7,  "name":"Biblioteca Proibida",    "art":"📚",  "desc":"Prateleiras de livros negros chegam ao teto. Conhecimento proibido aguarda quem tiver coragem.",                                                                          "exits":[6,8],  "event":"loot",   "enemy":None},
    {"id":8,  "name":"Câmara de Suplícios",    "art":"⛓",  "desc":"Instrumentos enferrujados e grilhões na parede. Fantasmas lamentosos pairam pelo ar gélido.",                                                                            "exits":[7,9],  "event":"enemy",  "enemy":"fantasma"},
    {"id":9,  "name":"Forja Maldita",          "art":"🔥",  "desc":"Uma forja ainda ativa, alimentada por chamas infernais. Um demônio ferreiro trabalha sua arte negra.",                                                                    "exits":[8,4],  "event":"enemy",  "enemy":"demonio"},
    {"id":10, "name":"Jardim Podre",           "art":"🍄",  "desc":"Fungos gigantes e plantas carnívoras crescem nesta câmara úmida. Um cogumelo especial brilha no centro.",                                                               "exits":[5],    "event":"loot",   "enemy":None},
]

ENEMIES = {
    "goblin":     {"name":"Goblin Corredor",       "icon":"👺", "hp":12, "atk":4, "def":1, "xp":10, "gold":5,  "desc":"Pequeno, rápido e covarde. Mas a mordida dói!"},
    "esqueleto":  {"name":"Esqueleto Guardião",    "icon":"💀", "hp":18, "atk":5, "def":3, "xp":15, "gold":8,  "desc":"Ossos crepitam a cada passo. Imune a veneno."},
    "alquimista": {"name":"Alquimista Morto-vivo", "icon":"🧪", "hp":20, "atk":6, "def":2, "xp":18, "gold":12, "desc":"Lança poções explosivas. Cuidado com a magia!"},
    "fantasma":   {"name":"Fantasma Lamentoso",    "icon":"👻", "hp":15, "atk":7, "def":0, "xp":20, "gold":10, "desc":"Atravessa paredes. Ataques físicos têm menos efeito."},
    "demonio":    {"name":"Demônio Ferreiro",       "icon":"😈", "hp":28, "atk":9, "def":4, "xp":30, "gold":20, "desc":"Forjado nas chamas do inferno. Muito perigoso!"},
    "maldrath":   {"name":"Rei Maldrath",           "icon":"💀", "hp":45, "atk":12,"def":5, "xp":100,"gold":50, "desc":"O senhor das trevas desperta. Sua hora chegou!"},
}

LOOT_TABLE = [
    {"name":"Poção de Vida",     "icon":"🧪", "qty":1, "type":"heal", "value":15},
    {"name":"Poção de Mana",     "icon":"💙", "qty":1, "type":"mana", "value":10},
    {"name":"Pergaminho Rúnico", "icon":"📜", "qty":1, "type":"mana", "value":15},
    {"name":"Erva Curativa",     "icon":"🌿", "qty":1, "type":"heal", "value":8},
]

MAP_LAYOUT = [
    [0,  1,  2,  3,  4],
    [5,  6,  7,  8,  9],
    [-1, 10,-1, -1, -1],
]

# ─── ESTADO DO JOGO ───────────────────────────────────────────────────────────
def tela_inicial():
    choice = None

    def start_game():
        nonlocal choice
        choice = "start"
        root.destroy()

    def exit_game():
        nonlocal choice
        choice = "exit"
        root.destroy()

    root = tk.Tk()
    root.title("⚔  Cavernas de Maldrath")
    root.configure(bg=BG)
    root.resizable(False, False)
    tk.Label(root, text="⚔  Cavernas de Maldrath", font=FONT_TITLE,
             bg=BG, fg=GOLD_L).pack(padx=20, pady=(20,10))
    tk.Label(root, text="Um RPG de Aventura e Combate em Python\n\n"
                        "Explore as cavernas, derrote monstros e desafie o Rei Maldrath!\n\n"
                        "Escolha uma opção:", font=FONT_BODY,
             bg=BG, fg=TEXT, justify="center").pack(padx=20, pady=(0,20))

    btn_frame = tk.Frame(root, bg=BG)
    btn_frame.pack(pady=(0,20))

    btn_start = tk.Button(btn_frame, text="🚀 Iniciar Jogo", command=start_game,
                          font=FONT_BTN, bg=GREEN, fg=TEXT, relief="flat",
                          activebackground=PANEL, activeforeground=GOLD_L,
                          padx=20, pady=10, cursor="hand2")
    btn_start.pack(side="left", padx=10)

    btn_exit = tk.Button(btn_frame, text="❌ Sair", command=exit_game,
                         font=FONT_BTN, bg=RED, fg=TEXT, relief="flat",
                         activebackground=PANEL, activeforeground=GOLD_L,
                         padx=20, pady=10, cursor="hand2")
    btn_exit.pack(side="left", padx=10)

    root.mainloop()
    return choice

def new_player():
    return {"hp":30,"maxHp":30,"mp":20,"maxMp":20,"xp":0,"xpNext":50,
            "level":1,"atk":5,"def":2,"mag":4,"gold":15,"pos":0}

def new_game_state():
    rooms = [dict(r) for r in ROOMS]
    return {
        "player": new_player(),
        "enemy":  None,
        "state":  "explore",
        "visited": {0},
        "rooms":  rooms,
        "inventory": [
            {"name":"Poção de Vida","icon":"🧪","qty":2,"type":"heal","value":15},
            {"name":"Poção de Mana","icon":"💙","qty":1,"type":"mana","value":10},
            {"name":"Pão Duro",     "icon":"🍞","qty":1,"type":"heal","value":5},
        ],
    }

# ─── JANELA PRINCIPAL ─────────────────────────────────────────────────────────
class RPGApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("⚔  Cavernas de Maldrath")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.G = new_game_state()
        self._build_ui()
        self._log("Você adentra as Cavernas de Maldrath. Que os deuses te protejam...", "story")
        self._log("Objetivo: Derrote o Rei Maldrath no Salão do Rei Morto!", "info")
        self._refresh()

    # ── Layout ────────────────────────────────────────────────────────────────
    def _build_ui(self):
        self._build_header()
        mid = tk.Frame(self, bg=BG)
        mid.pack(fill="both", expand=True, padx=6, pady=2)
        self._build_left(mid)
        self._build_right(mid)
        self._build_footer()

    def _build_header(self):
        hf = tk.Frame(self, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        hf.pack(fill="x", padx=6, pady=(6,2))
        tk.Label(hf, text="⚔  Cavernas de Maldrath", font=FONT_TITLE,
                 bg=PANEL, fg=GOLD_L).pack(side="left", padx=12, pady=6)
        stats = tk.Frame(hf, bg=PANEL)
        stats.pack(side="right", padx=10, pady=4)
        self._hp_lbl  = self._stat_bar(stats, "HP",  HP_C)
        self._mp_lbl  = self._stat_bar(stats, "MP",  MP_C)
        self._xp_lbl  = self._stat_bar(stats, "XP",  XP_C)
        self._lv_lbl  = tk.Label(stats, text="Nv 1", font=FONT_SMALL, bg=PANEL, fg=GOLD_L)
        self._lv_lbl.pack(side="left", padx=6)
        self._gold_lbl = tk.Label(stats, text="💰 15", font=FONT_SMALL, bg=PANEL, fg=TEXT)
        self._gold_lbl.pack(side="left", padx=4)

    def _stat_bar(self, parent, label, color):
        f = tk.Frame(parent, bg=PANEL)
        f.pack(side="left", padx=5)
        tk.Label(f, text=label, font=("Consolas",8), bg=PANEL, fg=MUTED).pack()
        cv = tk.Canvas(f, width=80, height=8, bg="#111", highlightthickness=0)
        cv.pack()
        bar = cv.create_rectangle(0,0,80,8, fill=color, outline="")
        lbl = tk.Label(f, text="?/?", font=("Consolas",9), bg=PANEL, fg=TEXT)
        lbl.pack()
        return {"canvas":cv,"bar":bar,"label":lbl,"color":color}

    def _update_bar(self, bar_dict, val, max_val, text):
        w = int(80 * val / max(max_val,1))
        bar_dict["canvas"].coords(bar_dict["bar"], 0,0,w,8)
        bar_dict["label"].config(text=text)

    def _build_left(self, parent):
        lf = tk.Frame(parent, bg=BG)
        lf.pack(side="left", fill="both", expand=True, padx=(0,4))

        # Cena
        sf = tk.Frame(lf, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        sf.pack(fill="x", pady=(0,4))
        self._scene_title = tk.Label(sf, text="Entrada da Caverna", font=FONT_SUB,
                                      bg=PANEL, fg=GOLD, anchor="w")
        self._scene_title.pack(fill="x", padx=10, pady=(8,2))
        self._scene_art = tk.Label(sf, text="🗺", font=("Segoe UI Emoji",36),
                                    bg=PANEL2, width=8, height=2)
        self._scene_art.pack(padx=10, pady=4)
        self._scene_desc = tk.Label(sf, text="", font=FONT_BODY, bg=PANEL, fg=TEXT,
                                     wraplength=440, justify="left", anchor="w")
        self._scene_desc.pack(fill="x", padx=10, pady=(2,10))

        # Inimigo
        self._enemy_frame = tk.Frame(lf, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        self._enemy_frame.pack(fill="x", pady=(0,4))
        tk.Label(self._enemy_frame, text="INIMIGO", font=("Consolas",9),
                 bg=PANEL, fg=MUTED).pack(anchor="w", padx=10, pady=(6,0))
        self._enemy_name = tk.Label(self._enemy_frame, text="—", font=FONT_SUB,
                                     bg=PANEL, fg="#f07050")
        self._enemy_name.pack(anchor="w", padx=10)
        self._enemy_bar_dict = self._stat_bar(self._enemy_frame, "HP", HP_C)
        self._enemy_bar_dict["canvas"].pack_configure(padx=10)
        self._enemy_bar_dict["label"].pack_configure(padx=10)
        self._enemy_desc_lbl = tk.Label(self._enemy_frame, text="", font=FONT_SMALL,
                                         bg=PANEL, fg=MUTED, wraplength=440, justify="left")
        self._enemy_desc_lbl.pack(anchor="w", padx=10, pady=(2,8))

        # Log
        lf2 = tk.Frame(lf, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        lf2.pack(fill="both", expand=True)
        tk.Label(lf2, text="LOG DE BATALHA", font=("Consolas",9),
                 bg=PANEL, fg=MUTED).pack(anchor="w", padx=8, pady=(6,0))
        self._log_text = tk.Text(lf2, height=9, bg=PANEL2, fg=TEXT, font=FONT_LOG,
                                  state="disabled", wrap="word", bd=0,
                                  highlightthickness=0, padx=6, pady=4)
        self._log_text.pack(fill="both", expand=True, padx=6, pady=(2,6))
        self._log_text.tag_config("combat", foreground=COMBAT)
        self._log_text.tag_config("loot",   foreground=LOOT_C)
        self._log_text.tag_config("info",   foreground=INFO_C)
        self._log_text.tag_config("heal",   foreground=HEAL_C)
        self._log_text.tag_config("story",  foreground=TEXT)
        sb = tk.Scrollbar(lf2, command=self._log_text.yview)
        self._log_text.config(yscrollcommand=sb.set)

    def _build_right(self, parent):
        rf = tk.Frame(parent, bg=BG, width=240)
        rf.pack(side="right", fill="y")
        rf.pack_propagate(False)

        # Mapa
        mf = tk.Frame(rf, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        mf.pack(fill="x", pady=(0,4))
        tk.Label(mf, text="MAPA", font=("Consolas",9), bg=PANEL, fg=MUTED).pack(pady=(6,2))
        self._map_frame = tk.Frame(mf, bg=PANEL)
        self._map_frame.pack(padx=8, pady=(0,8))
        self._map_cells = {}
        for row_i, row in enumerate(MAP_LAYOUT):
            for col_i, rid in enumerate(row):
                if rid < 0:
                    tk.Frame(self._map_frame, bg=PANEL, width=38, height=38).grid(
                        row=row_i, column=col_i, padx=1, pady=1)
                    continue
                cell = tk.Label(self._map_frame, text="?", width=3, height=1,
                                 font=("Segoe UI Emoji",14), bg=PANEL2,
                                 fg="#333", relief="flat",
                                 highlightbackground=BORDER, highlightthickness=1)
                cell.grid(row=row_i, column=col_i, padx=1, pady=1)
                self._map_cells[rid] = cell

        # Inventário
        inv_f = tk.Frame(rf, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        inv_f.pack(fill="x", pady=(0,4))
        tk.Label(inv_f, text="INVENTÁRIO  (clique p/ usar)", font=("Consolas",9),
                 bg=PANEL, fg=MUTED).pack(anchor="w", padx=8, pady=(6,2))
        self._inv_frame = tk.Frame(inv_f, bg=PANEL)
        self._inv_frame.pack(fill="x", padx=6, pady=(0,8))

        # Stats
        st_f = tk.Frame(rf, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        st_f.pack(fill="x")
        tk.Label(st_f, text="STATS", font=("Consolas",9), bg=PANEL, fg=MUTED).pack(
            anchor="w", padx=8, pady=(6,2))
        self._atk_lbl = tk.Label(st_f, text="⚔ Ataque: 5",  font=FONT_SMALL, bg=PANEL, fg=GOLD_L)
        self._def_lbl = tk.Label(st_f, text="🛡 Defesa: 2",  font=FONT_SMALL, bg=PANEL, fg="#80a0e0")
        self._mag_lbl = tk.Label(st_f, text="✨ Magia:  4",  font=FONT_SMALL, bg=PANEL, fg="#b080e0")
        for w in (self._atk_lbl, self._def_lbl, self._mag_lbl):
            w.pack(anchor="w", padx=10, pady=1)
        tk.Frame(st_f, bg=PANEL, height=6).pack()

    def _build_footer(self):
        ff = tk.Frame(self, bg=PANEL, highlightbackground=BORDER, highlightthickness=1)
        ff.pack(fill="x", padx=6, pady=(2,6))
        self._btn_frame = tk.Frame(ff, bg=PANEL)
        self._btn_frame.pack(fill="x", padx=8, pady=8)

    # ── Log ───────────────────────────────────────────────────────────────────
    def _log(self, msg, tag="story"):
        self._log_text.config(state="normal")
        self._log_text.insert("1.0", msg + "\n", tag)
        self._log_text.config(state="disabled")

    # ── Refresh completo ──────────────────────────────────────────────────────
    def _refresh(self):
        p = self.G["player"]
        # Barras
        self._update_bar(self._hp_lbl, p["hp"], p["maxHp"], f"{p['hp']}/{p['maxHp']}")
        self._update_bar(self._mp_lbl, p["mp"], p["maxMp"], f"{p['mp']}/{p['maxMp']}")
        self._update_bar(self._xp_lbl, p["xp"], p["xpNext"], f"{p['xp']}/{p['xpNext']}")
        self._lv_lbl.config(text=f"Nv {p['level']}")
        self._gold_lbl.config(text=f"💰 {p['gold']}")
        # Stats
        self._atk_lbl.config(text=f"⚔  Ataque: {p['atk']}")
        self._def_lbl.config(text=f"🛡 Defesa: {p['def']}")
        self._mag_lbl.config(text=f"✨ Magia:  {p['mag']}")
        # Cena
        room = self.G["rooms"][p["pos"]]
        self._scene_title.config(text=room["name"])
        self._scene_art.config(text=room["art"])
        self._scene_desc.config(text=room["desc"])
        # Mapa
        self._refresh_map()
        # Inimigo
        self._refresh_enemy()
        # Inventário
        self._refresh_inventory()
        # Botões
        self._refresh_buttons()

    def _refresh_map(self):
        p = self.G["player"]
        for rid, cell in self._map_cells.items():
            r = self.G["rooms"][rid]
            if rid == p["pos"]:
                cell.config(text=r["art"], bg="#2e2010", fg=GOLD,
                             highlightbackground=GOLD)
            elif rid in self.G["visited"]:
                cell.config(text=r["art"], bg=PANEL2, fg=TEXT,
                             highlightbackground=BORDER)
            else:
                cell.config(text="?", bg=PANEL, fg="#333",
                             highlightbackground=BORDER)

    def _refresh_enemy(self):
        e = self.G["enemy"]
        if e:
            self._enemy_name.config(text=f"{e['icon']}  {e['name']}")
            self._update_bar(self._enemy_bar_dict, e["hp"], e["maxHp"],
                             f"{e['hp']}/{e['maxHp']}")
            self._enemy_desc_lbl.config(text=e["desc"])
        else:
            self._enemy_name.config(text="—")
            self._enemy_desc_lbl.config(text="")
            self._update_bar(self._enemy_bar_dict, 0, 1, "")

    def _refresh_inventory(self):
        for w in self._inv_frame.winfo_children():
            w.destroy()
        items = [i for i in self.G["inventory"] if i["qty"] > 0]
        if not items:
            tk.Label(self._inv_frame, text="Vazio", font=FONT_SMALL,
                     bg=PANEL, fg=MUTED).pack()
            return
        for idx, item in enumerate(items):
            row = tk.Frame(self._inv_frame, bg=PANEL2,
                           highlightbackground=BORDER, highlightthickness=1)
            row.pack(fill="x", pady=1)
            tk.Label(row, text=f"{item['icon']} {item['name']}", font=FONT_SMALL,
                     bg=PANEL2, fg=TEXT).pack(side="left", padx=6, pady=2)
            tk.Label(row, text=f"x{item['qty']}", font=("Consolas",9),
                     bg=PANEL2, fg=MUTED).pack(side="right", padx=6)
            row.bind("<Enter>", lambda e, r=row: r.config(highlightbackground=GOLD))
            row.bind("<Leave>", lambda e, r=row: r.config(highlightbackground=BORDER))
            row.bind("<Button-1>", lambda e, i=idx: self._use_item(i))
            for child in row.winfo_children():
                child.bind("<Button-1>", lambda e, i=idx: self._use_item(i))

    def _refresh_buttons(self):
        for w in self._btn_frame.winfo_children():
            w.destroy()
        state = self.G["state"]
        p     = self.G["player"]
        room  = self.G["rooms"][p["pos"]]

        def btn(text, cmd, style="normal"):
            colors = {
                "normal":  (PANEL2, BORDER, TEXT),
                "danger":  ("#2a0e06", "#703010", "#f07050"),
                "success": ("#0d1e06", "#4a7030", "#80d060"),
                "magic":   ("#060d1e", "#304870", "#80a0e0"),
            }
            bg, bd, fg = colors.get(style, colors["normal"])
            b = tk.Button(self._btn_frame, text=text, command=cmd,
                          font=FONT_BTN, bg=bg, fg=fg, relief="flat",
                          activebackground=PANEL, activeforeground=GOLD_L,
                          highlightbackground=bd, highlightthickness=1,
                          padx=10, pady=4, cursor="hand2")
            b.pack(side="left", padx=3)
            return b

        if state == "explore":
            for eid in room["exits"]:
                er = self.G["rooms"][eid]
                btn(f"🚶 {er['name']}", lambda i=eid: self._move_to(i))
            if room["event"] in ("none","heal","magic","loot"):
                btn("🛌 Descansar", self._rest, "success")

        elif state == "combat":
            btn("⚔  Atacar",             self._attack,    "danger")
            mp_ok = p["mp"] >= 5
            mb = btn(f"✨ Magia (5 MP)", self._cast_spell, "magic")
            if not mp_ok: mb.config(state="disabled", fg=MUTED)
            hb = btn(f"💚 Cura (8 MP)",  self._cast_heal,  "magic")
            if p["mp"] < 8: hb.config(state="disabled", fg=MUTED)
            btn("🏃 Fugir",              self._try_flee)

        elif state == "loot":
            btn("💎 Pegar Tesouro", self._collect_loot, "success")
            btn("⏭  Ignorar",       self._skip_loot)

        elif state == "dead":
            btn("💀 Recomeçar", self._restart, "danger")
            btn("🏠 Menu Principal", self._back_to_menu)

        elif state == "win":
            btn("🏆 Jogar Novamente", self._restart, "success")
            btn("🏠 Menu Principal", self._back_to_menu)

    # ── Ações ─────────────────────────────────────────────────────────────────
    def _move_to(self, room_id):
        G = self.G
        G["player"]["pos"] = room_id
        G["visited"].add(room_id)
        room = G["rooms"][room_id]
        self._log(f"Você entrou em: {room['name']}", "info")

        ev = room["event"]
        if ev == "enemy" and room["enemy"]:
            ed = ENEMIES[room["enemy"]]
            G["enemy"] = dict(ed)
            G["enemy"]["maxHp"] = ed["hp"]
            G["state"] = "combat"
            self._log(f"⚔  {ed['icon']} {ed['name']} aparece! Prepare-se!", "combat")
        elif ev == "boss" and room["enemy"]:
            ed = ENEMIES[room["enemy"]]
            G["enemy"] = dict(ed)
            G["enemy"]["maxHp"] = ed["hp"]
            G["state"] = "combat"
            self._log(f"💀 {ed['name']} desperta do sono eterno!", "combat")
            self._log('"Intruso! Sua alma pertence a Maldrath!"', "combat")
        elif ev == "heal":
            G["player"]["hp"] = G["player"]["maxHp"]
            G["player"]["mp"] = G["player"]["maxMp"]
            self._log("✨ A luz sagrada restaura seus HP e MP completamente!", "heal")
            room["event"] = "none"
            G["state"] = "explore"
        elif ev == "magic":
            G["player"]["mp"] = G["player"]["maxMp"]
            G["player"]["mag"] += 1
            self._log("🌑 O portal mágico pulsa em você. +1 Magia, MP cheio!", "loot")
            room["event"] = "none"
            G["state"] = "explore"
        elif ev == "loot":
            G["state"] = "loot"
        else:
            G["state"] = "explore"
        self._refresh()

    def _attack(self):
        G = self.G
        e = G["enemy"]
        p = G["player"]
        dmg = max(1, p["atk"] + random.randint(-2,2) - e["def"]//2)
        e["hp"] = max(0, e["hp"] - dmg)
        self._log(f"⚔  Você ataca {e['name']} por {dmg} de dano!", "combat")
        if e["hp"] <= 0:
            self._kill_enemy()
        else:
            self._enemy_turn()
        self._refresh()

    def _cast_spell(self):
        G = self.G
        p = G["player"]
        e = G["enemy"]
        if p["mp"] < 5: return
        p["mp"] -= 5
        dmg = max(3, p["mag"]*2 + random.randint(-2,3))
        e["hp"] = max(0, e["hp"] - dmg)
        self._log(f"✨ Raio de Mana causa {dmg} de dano mágico em {e['name']}!", "combat")
        if e["hp"] <= 0:
            self._kill_enemy()
        else:
            self._enemy_turn()
        self._refresh()

    def _cast_heal(self):
        G = self.G
        p = G["player"]
        if p["mp"] < 8: return
        p["mp"] -= 8
        healed = min(p["mag"]*3, p["maxHp"] - p["hp"])
        p["hp"] = min(p["maxHp"], p["hp"] + p["mag"]*3)
        self._log(f"💚 Feitiço de Cura restaura {healed} HP!", "heal")
        self._enemy_turn()
        self._refresh()

    def _try_flee(self):
        G = self.G
        if random.randint(1,3) >= 2:
            G["state"] = "explore"
            G["enemy"] = None
            prev = G["rooms"][G["player"]["pos"]]["exits"][0]
            G["player"]["pos"] = prev
            G["visited"].add(prev)
            self._log("🏃 Você fugiu com sucesso!", "info")
        else:
            self._log("🏃 Tentou fugir mas foi bloqueado!", "combat")
            self._enemy_turn()
        self._refresh()

    def _enemy_turn(self):
        G = self.G
        e = G["enemy"]
        p = G["player"]
        dmg = max(1, e["atk"] + random.randint(-2,2) - p["def"]//2)
        p["hp"] = max(0, p["hp"] - dmg)
        self._log(f"{e['icon']} {e['name']} te ataca por {dmg} de dano!", "combat")
        if p["hp"] <= 0:
            G["state"] = "dead"
            self._log("💀 Você foi derrotado... As trevas te consomem.", "combat")
            G["rooms"][p["pos"]]["desc"] = "Você jaz no chão frio da caverna. O silêncio das trevas eternas te envolve..."
            G["rooms"][p["pos"]]["art"] = "💀"

    def _kill_enemy(self):
        G = self.G
        e = G["enemy"]
        p = G["player"]
        p["xp"] += e["xp"]
        p["gold"] += e["gold"]
        self._log(f"🏆 {e['name']} foi derrotado! +{e['xp']} XP, +{e['gold']} ouro!", "loot")

        if p["xp"] >= p["xpNext"]:
            p["level"] += 1
            p["xp"] -= p["xpNext"]
            p["xpNext"] = int(p["xpNext"] * 1.5)
            p["maxHp"] += 8; p["hp"] = p["maxHp"]
            p["maxMp"] += 5; p["mp"] = p["maxMp"]
            p["atk"] += 2; p["def"] += 1; p["mag"] += 1
            self._log(f"⬆  LEVEL UP! Nível {p['level']}! Stats aumentados!", "loot")
            messagebox.showinfo("Level Up!", f"Parabéns! Você chegou ao Nível {p['level']}!\n\n+8 HP máx  +5 MP máx\n+2 Ataque  +1 Defesa  +1 Magia")

        G["rooms"][p["pos"]]["event"] = "none"
        G["enemy"] = None

        if p["pos"] == 4:
            G["state"] = "win"
            self._log("🏆 Você derrotou o Rei Maldrath! As Cavernas estão livres!", "loot")
            G["rooms"][4]["desc"] = "O Rei Maldrath ruiu em cinzas! A maldição de séculos se dissipou. Você é o herói das Cavernas de Maldrath! Seu nome será cantado por gerações!"
            G["rooms"][4]["art"] = "🏆"
            messagebox.showinfo("Vitória!", "🏆 PARABÉNS!\n\nVocê derrotou o Rei Maldrath\ne libertou as Cavernas!")
        else:
            G["state"] = "explore"

    def _use_item(self, idx):
        items = [i for i in self.G["inventory"] if i["qty"] > 0]
        if idx >= len(items): return
        item = items[idx]
        p = self.G["player"]
        if item["type"] == "heal":
            healed = min(item["value"], p["maxHp"] - p["hp"])
            p["hp"] = min(p["maxHp"], p["hp"] + item["value"])
            self._log(f"Você usou {item['icon']} {item['name']} e recuperou {healed} HP!", "heal")
        elif item["type"] == "mana":
            p["mp"] = min(p["maxMp"], p["mp"] + item["value"])
            self._log(f"Você usou {item['icon']} {item['name']} e recuperou {item['value']} MP!", "heal")
        item["qty"] -= 1
        self._refresh()

    def _collect_loot(self):
        gold = random.randint(10,30)
        self.G["player"]["gold"] += gold
        loot = random.choice(LOOT_TABLE)
        existing = next((i for i in self.G["inventory"] if i["name"]==loot["name"]), None)
        if existing:
            existing["qty"] += 1
        else:
            self.G["inventory"].append(dict(loot))
        self._log(f"💎 Você encontrou: {loot['icon']} {loot['name']} e {gold} moedas!", "loot")
        self.G["rooms"][self.G["player"]["pos"]]["event"] = "none"
        self.G["state"] = "explore"
        self._refresh()

    def _skip_loot(self):
        self._log("Você ignorou o tesouro e seguiu em frente.", "info")
        self.G["rooms"][self.G["player"]["pos"]]["event"] = "none"
        self.G["state"] = "explore"
        self._refresh()

    def _rest(self):
        p = self.G["player"]
        heal = max(1, p["maxHp"]//5)
        mana = max(1, p["maxMp"]//5)
        p["hp"] = min(p["maxHp"], p["hp"] + heal)
        p["mp"] = min(p["maxMp"], p["mp"] + mana)
        self._log(f"🛌 Você descansou brevemente. +{heal} HP, +{mana} MP.", "heal")
        self._refresh()

    def _restart(self):
        self.G = new_game_state()
        self._log_text.config(state="normal")
        self._log_text.delete("1.0", "end")
        self._log_text.config(state="disabled")
        self._log("Nova aventura iniciada. Boa sorte, herói!", "story")
        self._log("Objetivo: Derrote o Rei Maldrath no Salão do Rei Morto!", "info")
        self._refresh()

    def _back_to_menu(self):
        self.quit()


if __name__ == "__main__":
    while True:
        choice = tela_inicial()
        if choice == "start":
            app = RPGApp()
            app.mainloop()
        elif choice == "exit":
            break