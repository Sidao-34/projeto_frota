#Projeto Frota v1.0 - Sidnei Castanha
Frota = [
	{"placa":"ABC-1234","veiculo": "fiorino","km_atual": 15000, "ultima_revisao": 10000},
    {"placa": "XYZ-5678", "veiculo":"moto cargo", "km_atual":8500, "ultima_revisao": 5000}
]

def verificar_manutencao(veiculo):
   # Regra: Revisao a cada 5000 km
	if veiculo["km_atual"] - veiculo["ultima_revisao"] >= 5000:
		return"NECESSARIO REVISAO"
	else:
		return "OK"

for v in Frota:
	status=verificar_manutencao(v)
	print(f"veiculo: {v["veiculo"]} | Placa: {v['placa']} | status: {status}"),
	#PROJETO FROTA - MODULO DE SEGURAÇAE MANUTENÇÃO
#Desenvolvedor - Sidnei Castanha | Foco: Logistica de Elite

veiculos = [
	{"id":1, "modelo":"fiorino", "km_atual": 48500, "km_ultima_revisao": 40000,"tipo":"carro"},
	{"id":2, "modelo":"moto Cargo","km_atual": 12300, "km_ultima_revisao": 12000, "tipo":"moto"},
	{"id":3, "modelo":"VUC", "km_atual": 95200, "km_ultima_revisao": 875000, "tipo": "caminhão"}
]

def analisar_seguranca(frota):
	print(f"{"VEICULO":<12} | {"km_atual":<10} | {"status":<20}")
	print("-"*50)

	for v in frota:
		# definindo intervalo de revisão (carro: 10k, moto: 3k, caminhão: 15k)
		intervalo = 10000 if v["tipo"] == "carro" else 3000 if v["tipo"] == "moto" else 15000

		km_para_revisao = v["km_ultima_revisao"] + intervalo
		km_restante = km_para_revisao - v["km_atual"]

		# Lógica de alerta de segurança
		if km_restante <=0:
			status = "CRITICO: REVISAR AGORA!!"
		elif km_restante <= 500:
			status = "ALERTA: REVISAR EM BREVE"
		else:
			status = f"OK (faltam {km_restante}km)"

		print(f"{v["modelo"]:<12} | {v["km_atual"]:<1}0 | {status}")

# Executar a analise
analisar_seguranca(veiculos)
# PROJETOFROTA - GESTÃO FINANCEIRA E FILTRO DE ELITE
# Desenvolvedor: Sidnei Castanha

frota = [
	{"modelo":"Fiorino", "km_atual":15600,"ultima_revisao": 10000, "custo_previsto": 450},
	{"modelo": "Moto Cargo", "km_atual":8200, "ultima_revisao": 5000, "custo_previsto": 180},
	{"modelo": "VUC", "km_atual": 98000, "ultima_revisao": 80000, "custo_previsto": 1200},
]
