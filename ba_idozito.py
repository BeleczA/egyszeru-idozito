from ba_modul import ba_format_ido
class BAIdozito:
    def __init__(self, label, root):
        self.label = label
        self.root = root
        self.remaining = 0

    def indit(self, masodperc):
        self.remaining = masodperc
        self.szamlal()

    def szamlal(self):
        if self.remaining >= 0:
            formazott_ido = ba_format_ido(self.remaining)
            self.label.config(text=f"Hátralévő idő: {formazott_ido}")
            self.remaining -= 1
            self.root.after(1000, self.szamlal)
        else:
            self.label.config(text="Lejárt az idő!")
            self.root.bell()

