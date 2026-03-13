import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, "pt_BR.UTF-8")

# ENTRADAS
capital = float(input("Capital inicial: "))
aporte = float(input("Aporte mensal: "))
meses = float(input("Prazo (meses): "))
cdi_anual = float(input("CDI anual (%): "))/ 100
perc_cdb = float(input("Percentual do CDI - CDB (%): "))/ 100
perc_lci = float(input("Percentual do CDI - LCI/LCA (%): "))/100
taxa_fii = float(input("Rentabilidade base do FII (%): "))/100
meta = float(input("Meta financeira (R$): "))

# CDI mensal
cdi_mensal = math.pow((1 + cdi_anual), 1/12) - 1

# TOTAL INVESTIDO
total_investido = capital + (aporte * meses)

# CDB
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb = (capital * math.pow((1 + taxa_cdb), meses)) + (aporte * meses)
lucro_cdb = montante_cdb - total_investido
montante_cdb_liquido = total_investido + (lucro_cdb * 0.85)

# LCI/LCA
taxa_lci = cdi_mensal * perc_lci
montante_lci = (capital * math.pow((1 + taxa_lci), meses)) + (aporte * meses)

# POUPANÇA
taxa_poupanca = 0.005
montante_poupanca = (capital * math.pow((1 + taxa_poupanca), meses)) + (aporte * meses)

# FII
valor_base_fii = (capital * math.pow((1 + taxa_fii),meses) + aporte * ((math.pow((1 + taxa_fii),meses) - 1) / taxa_fii))

variacao1 = random.uniform(-0.03, 0.03)
variacao2 = random.uniform(-0.03, 0.03)
variacao3 = random.uniform(-0.03, 0.03)
variacao4 = random.uniform(-0.03, 0.03)
variacao5 = random.uniform(-0.03, 0.03)

fii1 = valor_base_fii * (1 + variacao1)
fii2 = valor_base_fii * (1 + variacao2)
fii3 = valor_base_fii * (1 + variacao3)
fii4 = valor_base_fii * (1 + variacao4)
fii5 = valor_base_fii * (1 + variacao5)

valores_fii = ( (fii1, fii2, fii3, fii4, fii5) )

media_fii = statistics.mean(valores_fii)
mediana_fii = statistics.median(valores_fii)
desvio_fii = statistics.stdev(valores_fii)

# DATAS
data_simulacao = datetime.date.today()
data_resgate = data_simulacao + datetime.timedelta(days=meses * 30)

# META
meta_atingida = (montante_cdb_liquido >= meta or montante_lci >= meta or montante_poupanca >= meta or media_fii >= meta)

# BLOCOS
blocos_cdb = int(montante_cdb_liquido / 1000)
blocos_lci = int(montante_lci / 1000)
blocos_poup = int(montante_poupanca / 1000)
blocos_fii = int(media_fii / 1000)

# RELATÓRIO

print("\n=====================================")
print("PyInvest - Simulador de Investimentos")
print("=====================================")
print(f"Data da simulação: {data_simulacao.strftime('%d/%m/%Y')}")
print(f"Data estimada de resgate: {data_resgate.strftime('%d/%m/%Y')}")
print("=====================================")

print(f"\nTOTAL INVESTIDO: {locale.currency(total_investido, grouping=True)}")

print("\n---RESULTADOS FINANCEIROS---")
print(f"CDB: {locale.currency(montante_cdb_liquido, grouping=True)}")
print("█" * blocos_cdb)

print(f"\nLCI/LCA: {locale.currency(montante_lci, grouping=True)}")
print("█" * blocos_lci)

print(f"\nPoupança: {locale.currency(montante_poupanca, grouping=True)}")
print("█" * blocos_poup)

print(f"\nFII (média): {locale.currency(media_fii, grouping=True)}")
print("█" * blocos_fii)

print("\n---ESTATÍSTICAS DO FII---")
print(f"Mediana: {locale.currency(mediana_fii, grouping=True)}")
print(f"Desvio padrão: {locale.currency(desvio_fii, grouping=True)}")

print(f"\nMeta atingida: {meta_atingida}")
print("=====================================")
