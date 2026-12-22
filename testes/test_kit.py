"""Rode na raiz do kit: python -m unittest discover testes"""
import http.client, json, os, pathlib, re, shutil, socket, subprocess, sys, tempfile, time, unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))
from conferir import conferir  # noqa: E402


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pasta = pathlib.Path(tempfile.mkdtemp())
        shutil.copytree(RAIZ / "base", cls.pasta / "p")
        cls.p = cls.pasta / "p"
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            cls.porta = s.getsockname()[1]
        cls.srv = subprocess.Popen([sys.executable, "servidor.py"], cwd=cls.p, env={**os.environ, "PORTA": str(cls.porta)}, stdout=subprocess.DEVNULL)
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", cls.porta), .2).close()
                break
            except OSError:
                time.sleep(.1)

    @classmethod
    def tearDownClass(cls):
        cls.srv.kill()
        cls.srv.wait()
        shutil.rmtree(cls.pasta, ignore_errors=True)

    def pede(self, rota, host=None):
        c = http.client.HTTPConnection("127.0.0.1", self.porta, timeout=5)
        c.request("GET", rota, headers={"Host": host or f"127.0.0.1:{self.porta}"})
        r = c.getresponse()
        corpo = r.read()
        c.close()
        return r.status, corpo

    def avisa(self, *a):
        return subprocess.run([sys.executable, "avisar.py", *a], cwd=self.p, capture_output=True).returncode

    def equipe(self, *ids):
        (self.p / "equipe.json").write_text(json.dumps([dict(id=i, nome=i, sala=i, cor="#888888") for i in ids]), "utf-8")

    def test_pagina_e_equipe_vazia(self):
        self.equipe()
        self.assertEqual(self.pede("/")[0], 200)
        self.assertEqual(json.loads(self.pede("/estado")[1]), [])

    def test_estado_acompanha_o_aviso(self):
        self.equipe("um", "dois")
        self.assertEqual(self.avisa("um", "espera", "Posso seguir?"), 0)
        e = json.loads(self.pede("/estado")[1])
        self.assertEqual((e[0]["status"], e[0]["faz"], e[1]["status"]), ("espera", "Posso seguir?", "livre"))
        self.assertEqual(self.avisa("um", "livre"), 0)
        self.assertEqual(json.loads(self.pede("/estado")[1])[0]["status"], "livre")

    def test_aviso_invalido(self):
        self.equipe("um")
        self.assertNotEqual(self.avisa("outro", "livre"), 0)
        self.assertNotEqual(self.avisa("um", "dormindo"), 0)

    def test_recusa_endereco_e_arquivo(self):
        self.assertEqual(self.pede("/estado", "site.example")[0], 403)
        self.assertEqual(self.pede("/equipe.json")[0], 404)
        self.assertEqual(self.pede("/../servidor.py")[0], 404)


class Kit(unittest.TestCase):
    def test_equipe_do_kit_vem_vazia(self):
        self.assertEqual(json.loads((RAIZ / "base/equipe.json").read_text("utf-8")), [])

    def test_sem_dados_pessoais(self):
        self.assertEqual(conferir(RAIZ)[0], [])

    def test_conferidor_encontra_e_nao_mostra(self):
        with tempfile.TemporaryDirectory() as d:
            pathlib.Path(d, "a.txt").write_text("contato: alguem" + "@" + "dominio.com\n", "utf-8")
            self.assertEqual(conferir(d)[0], [("a.txt", 1, "e-mail")])

    def test_links_internos(self):
        def ancora(t):
            return re.sub(r"[^\w\- ]", "", t.strip().lower()).replace(" ", "-")
        for md in RAIZ.rglob("*.md"):
            for alvo in re.findall(r"\]\(([^)]+)\)", md.read_text("utf-8")):
                if alvo.startswith("http"):
                    continue
                arq, _, sec = alvo.partition("#")
                destino = (md.parent / arq).resolve() if arq else md
                self.assertTrue(destino.exists(), f"{md.name}: {alvo}")
                if sec:
                    titulos = [ancora(t) for t in re.findall(r"^#+ (.+)$", destino.read_text("utf-8"), re.M)]
                    self.assertIn(sec, titulos, f"{md.name}: {alvo}")


if __name__ == "__main__":
    unittest.main()
