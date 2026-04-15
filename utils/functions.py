import pandas as pd
import numpy as np
import random
from tqdm import tqdm

def monte_carlo_war(
    liczba_graczy: int,
    talia: list,
    if_jokery: bool,
    jokery: list,
    ilosc_rund: int,
    hierarchia_kart: dict,
    n: int
):

    k_ = pd.DataFrame()
    for l in tqdm(range(1, n + 1)):
        k = wojna(
                liczba_graczy = liczba_graczy,
                talia = talia, 
                if_jokery = if_jokery,
                jokery = jokery,
                ilosc_rund = ilosc_rund,
                hierarchia_kart = hierarchia_kart
        )
        k['monte_c'] = l
        k_ = pd.concat([k_, k])
    return k_

def wojna(
        liczba_graczy: int,
        talia: list,
        if_jokery: bool,
        jokery: list,
        ilosc_rund: int,
        hierarchia_kart: dict 
):
        # parametry gry
        # print(f'\nLiczba graczy:   {liczba_graczy}')
        # print('Talia:           Pełna' if '2_kier' in talia else 'Talia:           Połowa')
        # print('Jokery:          Tak' if jokery else 'Jokery:          Nie')
        # print('\n')
        # print('*' * 100)

        # rozgrywka
        talia = talia + jokery if if_jokery else talia

        # tasowanie
        random_seed = random.random()
        random.Random(random_seed).shuffle(talia)

        # rozdanie
        # print('Rozdanie...')
        rozdanie_ = [talia[i:i + liczba_graczy] for i in range(0, len(talia), liczba_graczy)]
        karty_graczy = {f'gracz_{i + 1}': [] for i in range(liczba_graczy)}
        for i in range(len(rozdanie_)):
                for j in range(len(rozdanie_[i])):
                        karty_graczy[f'gracz_{j + 1}'].append(rozdanie_[i][j])

        moc_kart_graczy = {f'gracz_{i+1}': [] for i in range(liczba_graczy)}
        suma_moc_kart_graczy = {f'gracz_{i+1}': [] for i in range(liczba_graczy)}
        for gracz in karty_graczy:
                for j in karty_graczy[gracz]:
                        moc = [key for key, val in hierarchia_kart.items() if j in val][0]
                        moc_kart_graczy[gracz].append(moc)
                suma_moc_kart_graczy[gracz] = sum(moc_kart_graczy[gracz])

        # podsumowanie
        # for i in range(1, liczba_graczy + 1):
        #         print(f'\n\tKarty gracza {i:<15}          {karty_graczy[f'gracz_{i}']}')  
        #         print(f'\tMoc kart gracza {i:<15}       {moc_kart_graczy[f'gracz_{i}']}')
        #         print(f'\tSuma mocy kart gracza {i:<15} {suma_moc_kart_graczy[f'gracz_{i}']}')
        #         print(f'\tIlość kart gracza {i:<15}     {len(karty_graczy[f'gracz_{i}'])}') 

        karty = {f'karty_{i}': '; '.join(karty_graczy[i]) for i in karty_graczy}
        suma_moc_kart = {f'suma_moc_kart_{i}': suma_moc_kart_graczy[i] for i in suma_moc_kart_graczy}
        ilosc_kart = {f'ilość_kart_{i}': len(karty_graczy[i]) for i in karty_graczy}

        data = karty | suma_moc_kart | ilosc_kart
        k = pd.DataFrame(data, index = [0])
        k['wojna'] = 'nie'

        for j in range(1, ilosc_rund + 1):
                # print('\n')
                # print('*' * 100)
                # print(f'Runda {j}')
                karty_graczy_runda, moc_kart_runda = [], []
                for i in range(1, liczba_graczy + 1):
                        if len(karty_graczy[f'gracz_{i}']) == 0:
                                # print(f'\n\tKarta gracza {i:<15}     Brak kart')
                                karty_graczy[f'gracz_{i}'].append(None)
                                karty_graczy_runda.append(None)
                                # print(f'\tMoc karty gracza {i:<15} {0}')
                                moc_kart_graczy[f'gracz_{i}'].append(0)
                                moc_kart_runda.append(0)
                        else:
                                random_seed = random.random()
                                random.Random(random_seed).shuffle(karty_graczy[f'gracz_{i}'])
                                # print(f'\n\tKarta gracza {i:<15}     {karty_graczy[f'gracz_{i}'][0]}')
                                karty_graczy_runda.append(karty_graczy[f'gracz_{i}'][0])
                                random.Random(random_seed).shuffle(moc_kart_graczy[f'gracz_{i}'])
                                # print(f'\tMoc karty gracza {i:<15} {moc_kart_graczy[f'gracz_{i}'][0]}')
                                moc_kart_runda.append(moc_kart_graczy[f'gracz_{i}'][0])                              

                max_ind = [i for i, j in enumerate(moc_kart_runda) if j == max(moc_kart_runda)]

                # nie ma wojny
                if len(max_ind) == 1:
                        # print('\n\tWojna                            Nie')
                        # print(f'\tKtóry gracz wygrywa              Gracz {max_ind[0]+1}')
                        for karta in karty_graczy_runda:
                                if karta != None:
                                        karty_graczy[f'gracz_{max_ind[0]+1}'].append(karta)

                        for gracz in karty_graczy:
                                karty_graczy[gracz].remove(karty_graczy[gracz][0])
                        
                        for moc in moc_kart_runda:
                                if moc != 0:
                                        moc_kart_graczy[f'gracz_{max_ind[0]+1}'].append(moc)
                        
                        for gracz in moc_kart_graczy:
                                moc_kart_graczy[gracz].remove(moc_kart_graczy[gracz][0])

                        for gracz in suma_moc_kart_graczy:
                                suma_moc_kart_graczy[gracz] = (sum(moc_kart_graczy[gracz]))

                        # print('_' * 100)

                        # podsumowanie
                        # for i in range(1, liczba_graczy + 1):
                                # print(f'\n\tKarty gracza {i:<15}          {karty_graczy[f'gracz_{i}']}')  
                                # print(f'\tMoc kart gracza {i:<15}       {moc_kart_graczy[f'gracz_{i}']}')
                                # print(f'\tSuma mocy kart gracza {i:<15} {suma_moc_kart_graczy[f'gracz_{i}']}')
                                # print(f'\tIlość kart gracza {i:<15}     {len(karty_graczy[f'gracz_{i}'])}') 

                        karty = {f'karty_{i}': '; '.join(karty_graczy[i]) for i in karty_graczy}
                        suma_moc_kart = {f'suma_moc_kart_{i}': suma_moc_kart_graczy[i] for i in suma_moc_kart_graczy}
                        ilosc_kart = {f'ilość_kart_{i}': len(karty_graczy[i]) for i in karty_graczy}

                        data = karty | suma_moc_kart | ilosc_kart
                        k_ = pd.DataFrame(data, index = [0])
                        k_['wojna'] = 'nie'
                        k_['kto_wygrywa'] = f'Gracz {max_ind[0]+1}'
                        k = pd.concat([k, k_]).reset_index(drop = True)
                
                # wojna
                else:
                        # print('\n\tWojna                            Tak')
                        karta_wojna_1, moc_wojna_1, karta_wojna_2, moc_wojna_2 = [], [], [], []
                        for i in range(len(max_ind)):
                                if len(karty_graczy[f'gracz_{max_ind[i]+1}']) >= 3:
                                        # print(f'\n\t\t1. Karta gracza {max_ind[i]+1}     {karty_graczy[f'gracz_{max_ind[i]+1}'][1]}')
                                        karty_graczy_runda.append(karty_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        karta_wojna_1.append(karty_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        # print(f'\t\t1. Moc gracza {max_ind[i]+1}     {moc_kart_graczy[f'gracz_{max_ind[i]+1}'][1]}')
                                        moc_kart_runda.append(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        moc_wojna_1.append(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        # print(f'\t\t2. Karta gracza {max_ind[i]+1}     {karty_graczy[f'gracz_{max_ind[i]+1}'][2]}')
                                        karty_graczy_runda.append(karty_graczy[f'gracz_{max_ind[i]+1}'][2])
                                        karta_wojna_2.append(karty_graczy[f'gracz_{max_ind[i]+1}'][2])
                                        # print(f'\t\t2. Moc gracza {max_ind[i]+1}     {moc_kart_graczy[f'gracz_{max_ind[i]+1}'][2]}')
                                        moc_kart_runda.append(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][2])
                                        moc_wojna_2.append(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][2])
                                if len(karty_graczy[f'gracz_{max_ind[i]+1}']) == 2:
                                        # print(f'\t\t1. Karta gracza {max_ind[i]+1}     {karty_graczy[f'gracz_{max_ind[i]+1}'][1]}')
                                        karty_graczy_runda.append(karty_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        karta_wojna_1.append(karty_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        # print(f'\t\t1. Moc gracza {max_ind[i]+1}     {moc_kart_graczy[f'gracz_{max_ind[i]+1}'][1]}')
                                        moc_kart_runda.append(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        moc_wojna_1.append(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][1])
                                        # print(f'\t\t2. Karta gracza {max_ind[i]+1}     brak kart')
                                        karty_graczy_runda.append(None)
                                        karta_wojna_2.append(None)
                                        # print(f'\t\t2. Moc gracza {max_ind[i]+1}     {0}')
                                        moc_kart_runda.append(0)
                                        moc_wojna_2.append(0)
                                if len(karty_graczy[f'gracz_{max_ind[i]+1}']) == 1:
                                        # print(f'\t\t1. Karta gracza {max_ind[i]+1}     brak kart')
                                        karty_graczy_runda.append(None)
                                        karta_wojna_1.append(None)
                                        # print(f'\t\t1. Moc gracza {max_ind[i]+1}     {0}')
                                        moc_kart_runda.append(0)
                                        moc_wojna_1.append(0)
                                        # print(f'\t\t2. Karta gracza {max_ind[i]+1}     brak kart')
                                        karty_graczy_runda.append(None)
                                        karta_wojna_2.append(None)
                                        # print(f'\t\t2. Moc gracza {max_ind[i]+1}     {0}')
                                        moc_kart_runda.append(0)
                                        moc_wojna_2.append(0)
                                max_ind_wojna = [i for i, j in enumerate(moc_wojna_2) if j == max(moc_wojna_2)]
                                # print(f'\n\tKtóry gracz wygrywa          Gracz {max_ind[max_ind_wojna[0]]+1}')

                        for karta in karty_graczy_runda:
                                if karta != None:
                                        karty_graczy[f'gracz_{max_ind[max_ind_wojna[0]]+1}'].append(karta)

                        for gracz in karty_graczy:
                                karty_graczy[gracz].remove(karty_graczy[gracz][0])

                        for moc in moc_kart_runda:
                                if moc != 0:
                                        moc_kart_graczy[f'gracz_{max_ind[max_ind_wojna[0]]+1}'].append(moc)
                        
                        for gracz in moc_kart_graczy:
                                moc_kart_graczy[gracz].remove(moc_kart_graczy[gracz][0])

                        for i in range(len(max_ind)):
                                if len(karty_graczy[f'gracz_{max_ind[i]+1}']) >= 1:
                                        karty_graczy[f'gracz_{max_ind[i]+1}'].remove(karty_graczy[f'gracz_{max_ind[i]+1}'][0])
                                if len(karty_graczy[f'gracz_{max_ind[i]+1}']) >= 1:
                                        karty_graczy[f'gracz_{max_ind[i]+1}'].remove(karty_graczy[f'gracz_{max_ind[i]+1}'][0])
                                if len(moc_kart_graczy[f'gracz_{max_ind[i]+1}']) >= 1:
                                        moc_kart_graczy[f'gracz_{max_ind[i]+1}'].remove(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][0])
                                if len(moc_kart_graczy[f'gracz_{max_ind[i]+1}']) >= 1:
                                        moc_kart_graczy[f'gracz_{max_ind[i]+1}'].remove(moc_kart_graczy[f'gracz_{max_ind[i]+1}'][0])
                        
                        for gracz in suma_moc_kart_graczy:
                                suma_moc_kart_graczy[gracz] = (sum(moc_kart_graczy[gracz]))

                        # print('_' * 100)
                        
                        # podsumowanie
                        for i in range(1, liczba_graczy + 1):
                                # print(f'\n\tKarty gracza {i:<15}          {karty_graczy[f'gracz_{i}']}')  
                                # print(f'\tMoc kart gracza {i:<15}       {moc_kart_graczy[f'gracz_{i}']}')
                                # print(f'\tSuma mocy kart gracza {i:<15} {suma_moc_kart_graczy[f'gracz_{i}']}')
                                # print(f'\tIlość kart gracza {i:<15}     {len(karty_graczy[f'gracz_{i}'])}') 

                                karty = {f'karty_{i}': '; '.join(karty_graczy[i]) for i in karty_graczy}
                                suma_moc_kart = {f'suma_moc_kart_{i}': suma_moc_kart_graczy[i] for i in suma_moc_kart_graczy}
                                ilosc_kart = {f'ilość_kart_{i}': len(karty_graczy[i]) for i in karty_graczy}

                        data = karty | suma_moc_kart | ilosc_kart
                        k_ = pd.DataFrame(data, index = [0])
                        k_['wojna'] = 'tak'
                        k_['kto_wygrywa'] = f'Gracz {max_ind[max_ind_wojna[0]]+1}'
                        k = pd.concat([k, k_]).reset_index(drop = True)

                cols = [x for x in k.columns if x.startswith('ilość')]
                if k.iloc[-1][cols].value_counts().to_dict().get(0) == liczba_graczy - 1:
                        break

        return k

