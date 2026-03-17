import pandas as pd
import os

dataset_path = r"C:\Users\filho\documentos_local\projects\UFRPE-modelagem_de_dados\dataset"
output_path = r"C:\Users\filho\documentos_local\projects\UFRPE-modelagem_de_dados\dataset_normalized"

os.makedirs(output_path, exist_ok=True)

# Carregar dados originais
print("Carregando dados originais...")
flights = pd.read_csv(os.path.join(dataset_path, "flights.csv"))
hotels = pd.read_csv(os.path.join(dataset_path, "hotels.csv"))
users = pd.read_csv(os.path.join(dataset_path, "users.csv"))

print(f"Voos: {len(flights)} registros")
print(f"Hotéis: {len(hotels)} registros")
print(f"Usuários: {len(users)} registros\n")

# ========== NORMALIZAÇÃO DE VOOS ==========
print("="*60)
print("NORMALIZANDO TABELA DE VOOS")
print("="*60)

routes = flights[['from', 'to', 'time', 'distance']].drop_duplicates().reset_index(drop=True)
routes['route_id'] = routes.index
routes = routes[['route_id', 'from', 'to', 'time', 'distance']]
routes.to_csv(os.path.join(output_path, "routes.csv"), index=False)
print(f"✓ Criada tabela ROUTES: {len(routes)} rotas únicas")

agencies = flights[['agency']].drop_duplicates().reset_index(drop=True)
agencies['agency_id'] = agencies.index
agencies = agencies[['agency_id', 'agency']]
agencies.to_csv(os.path.join(output_path, "agencies.csv"), index=False)
print(f"✓ Criada tabela AGENCIES: {len(agencies)} agências únicas")

flight_types = flights[['flightType']].drop_duplicates().reset_index(drop=True)
flight_types['flight_type_id'] = flight_types.index
flight_types = flight_types[['flight_type_id', 'flightType']]
flight_types.to_csv(os.path.join(output_path, "flight_types.csv"), index=False)
print(f"✓ Criada tabela FLIGHT_TYPES: {len(flight_types)} tipos únicos")

flights_normalized = flights.copy()
flights_normalized = flights_normalized.merge(routes[['route_id', 'from', 'to']], 
                                               on=['from', 'to'], how='left')
flights_normalized = flights_normalized.merge(agencies[['agency_id', 'agency']], 
                                               on=['agency'], how='left')
flights_normalized = flights_normalized.merge(flight_types[['flight_type_id', 'flightType']], 
                                               on=['flightType'], how='left')

flights_normalized = flights_normalized[['travelCode', 'userCode', 'route_id', 
                                         'flight_type_id', 'agency_id', 'price', 'date']]
flights_normalized.to_csv(os.path.join(output_path, "flights.csv"), index=False)
print(f"✓ Tabela FLIGHTS normalizada: {len(flights_normalized)} registros\n")

# ========== NORMALIZAÇÃO DE HOTÉIS ==========
print("="*60)
print("NORMALIZANDO TABELA DE HOTÉIS")
print("="*60)

hotels_info = hotels[['name', 'place', 'price']].drop_duplicates().reset_index(drop=True)
hotels_info['hotel_id'] = hotels_info.index
hotels_info = hotels_info[['hotel_id', 'name', 'place', 'price']]
hotels_info.to_csv(os.path.join(output_path, "hotels.csv"), index=False)
print(f"✓ Criada tabela HOTELS: {len(hotels_info)} hotéis únicos")

stays = hotels.copy()
stays = stays.merge(hotels_info[['hotel_id', 'name', 'place']], 
                    on=['name', 'place'], how='left')

stays = stays[['travelCode', 'userCode', 'hotel_id', 'days', 'date']]
stays.to_csv(os.path.join(output_path, "stays.csv"), index=False)
print(f"✓ Tabela STAYS normalizada: {len(stays)} registros\n")

# ========== NORMALIZAÇÃO DE USUÁRIOS ==========
print("="*60)
print("NORMALIZANDO TABELA DE USUÁRIOS")
print("="*60)

companies = users[['company']].drop_duplicates().reset_index(drop=True)
companies['company_id'] = companies.index
companies = companies[['company_id', 'company']]
companies.to_csv(os.path.join(output_path, "companies.csv"), index=False)
print(f"✓ Criada tabela COMPANIES: {len(companies)} empresas")

users_normalized = users.copy()
users_normalized = users_normalized.merge(companies[['company_id', 'company']], 
                                          on=['company'], how='left')
users_normalized = users_normalized[['code', 'company_id', 'name', 'gender', 'age']]
users_normalized.to_csv(os.path.join(output_path, "users.csv"), index=False)
print(f"✓ Tabela USERS normalizada: {len(users_normalized)} registros\n")

# ========== TABELA DE VIAGENS (Travel Master) ==========
print("="*60)
print("CRIANDO TABELA MESTRE DE VIAGENS")
print("="*60)

travels = pd.concat([
    flights[['travelCode', 'userCode']],
    hotels[['travelCode', 'userCode']]
]).drop_duplicates().reset_index(drop=True)

travels.to_csv(os.path.join(output_path, "travels.csv"), index=False)
print(f"✓ Tabela TRAVELS criada: {len(travels)} viagens\n")

# ========== SUMÁRIO DE NORMALIZAÇÃO ==========
print("="*60)
print("RESUMO DA NORMALIZAÇÃO PARA 3ª FORMA NORMAL")
print("="*60)
print("""
PROBLEMAS IDENTIFICADOS E RESOLVIDOS:

1. TABELA FLIGHTS (Original):
   ✗ Dependência transitiva: (from,to) → (time,distance)
   ✗ Atributos derivados e redundantes
   
   ✓ Solução: Criadas tabelas separadas:
     - ROUTES: rotas únicas com distância e tempo
     - AGENCIES: agências únicas
     - FLIGHT_TYPES: tipos de voo
     - FLIGHTS: apenas dados transacionais

2. TABELA HOTELS (Original):
   ✗ Atributo derivado: 'total' = price * days
   ✗ Dependência transitiva: hotel_name → price
   ✗ Redundância de dados
   
   ✓ Solução: Criadas tabelas separadas:
     - HOTELS: informações do hotel (nome, lugar, preço/diária)
     - STAYS: hospedagens (transacional)

3. TABELA USERS (Original):
   ✗ Empresa como valor direto
   
   ✓ Solução: Criadas tabelas separadas:
     - COMPANIES: empresas únicas
     - USERS: dados do usuário com chave estrangeira

ESTRUTURA FINAL (3NF):
""")

print("\n📊 ARQUIVOS GERADOS:\n")
files_info = {
    "companies.csv": f"{len(companies)} registros - Empresas",
    "users.csv": f"{len(users_normalized)} registros - Usuários",
    "travels.csv": f"{len(travels)} registros - Viagens (Master)",
    "routes.csv": f"{len(routes)} registros - Rotas (from, to, time, distance)",
    "agencies.csv": f"{len(agencies)} registros - Agências de voo",
    "flight_types.csv": f"{len(flight_types)} registros - Tipos de voo",
    "flights.csv": f"{len(flights_normalized)} registros - Voos (normalizado)",
    "hotels.csv": f"{len(hotels_info)} registros - Hotéis",
    "stays.csv": f"{len(stays)} registros - Hospedagens (normalizado)"
}

for file, info in files_info.items():
    print(f"  {file:<20} → {info}")

print(f"\n✓ Dados normalizados salvos em: {output_path}")
print("\n✓ NORMALIZAÇÃO CONCLUÍDA COM SUCESSO!")
