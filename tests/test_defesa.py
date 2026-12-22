import io, re, unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from defesa import dados
from defesa.__main__ import compara, limites, main
from defesa.escolhe import escolhe, texto
from defesa.simula import detecta, roda


def ids(r, chave):
    return [i for i, _ in r[chave]]


class Dados(unittest.TestCase):
    def test_toda_opcao_tem_limite_e_fonte(self):
        d = dados.carrega()
        self.assertEqual(len(d["opcoes"]), 6)
        for o in d["opcoes"]:
            self.assertGreaterEqual(len(o["limites"]), 4, o["id"])
            self.assertTrue(o["fontes"] and all(f.startswith("https://") for f in o["fontes"]))
            self.assertEqual(set(o["cobre"]), set(d["camadas"]))
            self.assertTrue(set(o["cobre"].values()) <= {"sim", "nao", "parte"})

    def test_nenhuma_cobre_tudo_de_graca(self):
        for o in dados.carrega()["opcoes"]:
            if o["gratis"]:
                self.assertIn("nao", o["cobre"].values(), o["id"])

    def test_compara_e_limites_mostram_todas(self):
        t = compara()
        for o in dados.carrega()["opcoes"]:
            self.assertIn(o["nome"], t)
            self.assertIn(o["limites"][0], limites(o["id"]))


class Escolhe(unittest.TestCase):
    def test_empresa_pequena(self):
        r = escolhe(15, 16, 2)
        self.assertEqual(ids(r, "comeca"), ["wazuh"])
        self.assertEqual(ids(r, "soma"), ["shuffle"])
        self.assertIn("xsiam", ids(r, "fora"))

    def test_sem_ninguem_olhando_nao_indica_nada(self):
        r = escolhe(15, 64, 0)
        self.assertEqual((r["comeca"], r["soma"]), ([], []))
        self.assertIn("1 hora", r["aviso"])

    def test_limites_de_memoria_do_wazuh(self):
        self.assertEqual(ids(escolhe(25, 8, 2), "comeca"), ["wazuh"])
        self.assertEqual(ids(escolhe(26, 8, 2), "comeca"), [])
        self.assertEqual(ids(escolhe(100, 16, 2), "comeca"), ["wazuh"])
        self.assertEqual(ids(escolhe(101, 64, 2), "comeca"), [])

    def test_security_onion(self):
        ok = escolhe(15, 32, 5, espelho=True)
        self.assertIn("securityonion", ids(ok, "soma"))
        self.assertIn("suricata", ids(ok, "fora"))
        for ruim in (dict(arquitetura="arm", espelho=True), dict(espelho=False)):
            self.assertIn("securityonion", ids(escolhe(15, 32, 5, **ruim), "fora"))
        self.assertIn("securityonion", ids(escolhe(15, 31, 5, espelho=True), "fora"))

    def test_xsiam_exige_verba_e_volume(self):
        self.assertIn("xsiam", ids(escolhe(80, 32, 5, orcamento=True, gb_dia=100), "soma"))
        self.assertIn("xsiam", ids(escolhe(80, 32, 5, orcamento=True, gb_dia=99), "fora"))
        self.assertIn("xsiam", ids(escolhe(80, 32, 5, gb_dia=500), "fora"))

    def test_verba_sem_volume_fica_em_aberto(self):
        r = escolhe(80, 32, 5, orcamento=True)
        self.assertEqual(ids(r, "falta"), ["xsiam"])
        self.assertNotIn("xsiam", ids(r, "fora"))
        self.assertIn("FALTA INFORMAÇÃO", texto(r))

    def test_wazuh_manda_conferir_o_que_nao_foi_informado(self):
        motivo = dict(escolhe(20, 8, 2)["comeca"])["wazuh"]
        for t in ("4 processadores", "120 GB de disco", "Linux"):
            self.assertIn(t, motivo)

    def test_shuffle_avisa_quando_nao_cabe_junto(self):
        self.assertIn("outra máquina", dict(escolhe(20, 8, 2)["soma"])["shuffle"])
        self.assertNotIn("outra máquina", dict(escolhe(20, 16, 2)["soma"])["shuffle"])
        self.assertIn("outra máquina", dict(escolhe(20, 32, 5, espelho=True)["soma"])["shuffle"])

    def test_cada_ferramenta_aparece_uma_vez(self):
        todas = sorted(o["id"] for o in dados.carrega()["opcoes"])
        for pc in (5, 60, 300):
            for ram in (2, 16, 64):
                for h in (1, 10):
                    for esp in (True, False):
                        for arq in ("x86", "arm"):
                            r = escolhe(pc, ram, h, arq, esp)
                            self.assertEqual(sorted(ids(r, "comeca") + ids(r, "soma") + ids(r, "falta") + ids(r, "fora")), todas)
                            self.assertTrue(texto(r))

    def test_entrada_errada(self):
        for args in ((0, 8, 1), (5, -1, 1), (5, 8, -1)):
            self.assertRaises(ValueError, escolhe, *args)
        self.assertRaises(ValueError, escolhe, 5, 8, 1, "mips")


class Simula(unittest.TestCase):
    def setUp(self):
        self.ev = dados.eventos()

    def test_automatico_para_inocente(self):
        r = roda(self.ev, "automatico")
        self.assertEqual(r["isolados"], ["SERVIDOR", "CONTABIL"])
        self.assertEqual(r["inocentes_parados"], ["CONTABIL"])

    def test_aprovacao_isola_so_o_atacado(self):
        r = roda(self.ev)
        self.assertEqual(r["isolados"], ["SERVIDOR"])
        self.assertEqual(r["inocentes_parados"], [])

    def test_mostra_o_que_ninguem_viu(self):
        self.assertEqual(roda(self.ev)["ataques_nao_vistos"], ["VENDAS"])

    def test_gabarito_nao_influencia_a_decisao(self):
        trocado = [{**e, "legitimo": not e["legitimo"]} for e in self.ev]
        self.assertEqual(roda(trocado)["isolados"], roda(self.ev)["isolados"])

    def test_poucas_senhas_erradas_nao_alertam(self):
        self.assertEqual([a["evento"]["computador"] for a in detecta(self.ev)], ["SERVIDOR", "SERVIDOR", "CONTABIL"])


class Comando(unittest.TestCase):
    def roda(self, *a):
        s, e = io.StringIO(), io.StringIO()
        with redirect_stdout(s), redirect_stderr(e):
            c = main(list(a))
        return c, s.getvalue(), e.getvalue()

    def test_comandos(self):
        for a in (["compara"], ["limites", "zeek"], ["simula"], ["simula", "--modo", "automatico", "--json"],
                  ["escolhe", "--computadores", "15", "--ram", "16", "--horas", "2"]):
            c, s, _ = self.roda(*a)
            self.assertEqual(c, 0)
            self.assertTrue(s.strip())

    def test_erro_claro(self):
        c, _, e = self.roda("escolhe", "--computadores", "0", "--ram", "8", "--horas", "1")
        self.assertEqual(c, 2)
        self.assertIn("erro:", e)


class SemDadoSensivel(unittest.TestCase):
    def test_enderecos_ficticios_e_sem_caminho_pessoal(self):
        raiz = Path(__file__).resolve().parents[1]
        for f in list((raiz / "defesa").glob("*")) + list(raiz.glob("*.md")):
            if f.is_file():
                t = f.read_text(encoding="utf-8")
                self.assertNotIn("/home/", t, f.name)
                for ip in re.findall(r"\b\d+\.\d+\.\d+\.\d+\b", t):
                    self.assertTrue(ip.startswith(("203.0.113.", "198.51.100.", "127.")), f"{f.name}: {ip}")


if __name__ == "__main__":
    unittest.main()
