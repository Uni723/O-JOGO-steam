import requests

STEAM_API_KEY = 'SUA_CHAVE_API_AQUI'
steam_id = '76561198034372127'  # Exemplo de SteamID64

def pegar_lista_de_jogos(api_key, steam_id):
    url = (
        f'https://api.steampowered.com/IPlayerService/GetOwnedGames/v1/'
        f'?key={api_key}&steamid={steam_id}&include_appinfo=true&include_played_free_games=true'
    )
    resposta = requests.get(url)
    if resposta.status_code == 200:
        dados = resposta.json()
        jogos = dados.get('response', {}).get('games', [])
        if jogos:
            print(f'Jogos encontrados: {len(jogos)}')
            for jogo in jogos:
                nome = jogo.get('name', 'Desconhecido')
                horas = jogo.get('playtime_forever', 0) // 60  # minutos para horas
                print(f'- {nome} ({horas} horas jogadas)')
        else:
            print('Nenhum jogo encontrado para esse usuário.')
    else:
        print(f'Erro ao acessar a API: {resposta.status_code}')

if __name__ == "__main__":
    pegar_lista_de_jogos(STEAM_API_KEY, steam_id)
