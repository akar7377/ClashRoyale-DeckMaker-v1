import os
import requests
import json
from dotenv import load_dotenv
import random


#preset definitions

#json
f_roles=open("cards_roles.json","r")
cards_data=json.load(f_roles)

#api link
base_url="https://api.clashroyale.com/v1"

#preset
count=0
deck_limit=8
deck_elixir=0
max_level=0
champ_count=0

#used card
used_cards=set()

#level lookup dictionary
level_lookup={}

#deck
deck1=[]

#level offset
rarity_offset={
    "common":0,
    "rare":2,
    "epic":4,
    "legendary":8,
    "champion":10
}


#role count
dict_count={
    "win_condition":0,
    "bridge_rush":0,
    "tank":0,
    "building":0,
    "range":0,
    "tank_killer":0,
    "air_target":0,
    "splash":0,
    "mini_tank":0,
    "big_spell":0,
    "stun":0,
    "small_spell":0,
    "cycle":0,
    "spawner":0,
    "flying":0,
    "gimick":0,
    "swarm":0,
}

#deck requirements
#required
required={
    "win_condition":1,
    "tank_killer":1,
    "splash":2,
    "big_spell":1,
    "small_spell":1,
    "mini_tank":1,
}

#preferred
preferred={
    "building":1,
    "stun":1,
    "cycle":1,
    "air_target":2,
    "bridge_rush":1,
}

#secondary
secondary_requirements={
    "air_target":3,
    "stun":1,
    "swarm":2,
    "cycle":2
}

#fillers
filler=[
    "cycle","swarm"
]

#exclusive cards
exclusive_roles=[
    "win_condition",
    "big_spell",
    "small_spell"
]


#functions
#getting player code
def player_code():
    player_code=input("Enter the player code")
    player=player_code.strip().upper()
    if player.startswith("#"):
        player=player[1:]
    m_code="%23"+player
    return m_code

#accessing api
def get_playerinfo(tag):
    load_dotenv()
    Token=(os.getenv("MY_KEY"))
    headers={"Authorization": f"Bearer {Token}"}
    url=f"{base_url}/players/{tag}"
    response=requests.get(url,headers=headers)
    if response.status_code==200:
        info=response.json()
        return info
    else:
        print(f"Error status code {response.status_code}")
        return None

#count of roles
def roles_filled(name):
    primary=cards_data[name]["primary_role"]
    dict_count[primary]+=1
    for i in cards_data[name]["secondary_roles"]:
        dict_count[i]+=1

#card is added to deck
def select_card(name):
    global deck_elixir
    global champ_count

    if cards_data[name]["rarity"]=="champion":
        champ_count+=1
    
    roles_filled(name)
    deck1.append(name)
    used_cards.add(name)
    deck_elixir+=cards_data[name]["elixir"]

#elixir check
def check_elixir(name,c):
    min_elixir=2.6
    max_elixir=4.5
    fut_elixir=(deck_elixir + cards_data[name]["elixir"])/(c+1)
    if (fut_elixir>max_elixir):
        return False
    else:
        return True

def display_deck(deck):
    elixir=0
    print("the deck is")
    for card in deck:
        primary=cards_data[card]["primary_role"]
        print(f"level {level_lookup[card]:<2}  {card:<17} \t role -->{primary}")
        elixir+=cards_data[card]["elixir"]
    avg_elixir=round(elixir/8,1)
    print(f"Average elixir :{avg_elixir}")


#main function
main_code=player_code()
player_info=get_playerinfo(main_code)

if player_info:
    print("Data acquired")
    print(f"Name: {player_info["name"]}")
    print(f"trophies: {player_info["trophies"]}")
    player_cards=player_info["cards"]
    random.shuffle(player_cards)
    for card in player_cards:
        if card["name"] in cards_data:
            rarity=cards_data[card["name"]]["rarity"]
            card["actual_level"]=card["level"]+rarity_offset[rarity]
            level_lookup[card["name"]]=card["actual_level"]
            if(max_level<card["actual_level"] ):
                max_level=card["actual_level"]
    min_level=max_level-2
    #required
    for card in player_cards:
        if count>=deck_limit:
            break
        else:
            if (card["name"] in cards_data and card["name"] not in used_cards):
                e_check=check_elixir(card["name"],count)
                card_level=card["actual_level"]
                if (e_check and card_level>=min_level):
                    primary=cards_data[card["name"]]["primary_role"]
                    if (primary in required and dict_count[primary]<required[primary]):
                        if (champ_count>=1 and cards_data[card["name"]]["rarity"]=="champion"):
                            continue
                        else:
                            select_card(card["name"])
                            count+=1
                            continue
    #preferred
    for card in player_cards:
        if count>=deck_limit:
            break
        else:
            if (card["name"] in cards_data and card["name"] not in used_cards):
                e_check=check_elixir(card["name"],count)
                card_level=card["actual_level"]
                if (e_check and card_level>=min_level):
                    #primary
                    primary=cards_data[card["name"]]["primary_role"]
                    if (primary in exclusive_roles):
                        continue
                    else:
                        if (primary in preferred and dict_count[primary]<preferred[primary]):
                            if (champ_count>=1 and cards_data[card["name"]]["rarity"]=="champion"):
                                continue
                            else:
                                select_card(card["name"])
                                count+=1
                                continue
                    #secondary
                    for role in cards_data[card["name"]]["secondary_roles"]:
                        if (role in preferred and dict_count[role]<preferred[role]):
                            if (champ_count>=1 and cards_data[card["name"]]["rarity"]=="champion"):
                                break
                            else:
                                select_card(card["name"])
                                count+=1
                                break
    #fillers
    if count>=deck_limit:
        pass
    else:
        for card in player_cards:
            if count>=deck_limit:
                break
            else:
                if (card["name"] in cards_data and card["name"] not in used_cards):
                    e_check=check_elixir(card["name"],count)
                    if e_check:
                        if cards_data[card["name"]]["primary_role"] in filler:
                            for role in cards_data[card["name"]]["secondary_roles"]:
                                needed=(
                                    secondary_requirements.get(role,0)
                                    -preferred.get(role,0)
                                    -required.get(role,0)
                                )
                                if (dict_count[role]<needed):
                                    select_card(card["name"])
                                    count+=1
                                    break   
    #failproof
    if count>=deck_limit:
        pass
    else:
        for card in player_cards:
            if count>=deck_limit:
                break
            else:
                if (card["name"] in cards_data and card["name"] not in used_cards):
                    e_check=check_elixir(card["name"],count)
                    if e_check:
                        select_card(card["name"])
                        count+=1
                        break  


    

display_deck(deck1)        

#close json 
f_roles.close()
