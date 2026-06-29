import math

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats

from datetime import datetime
import json

def plot_results_by_request_rate(
        seconds_5,
        response_5,
        seconds_50,
        response_50,
        seconds_500,
        response_500,
        req_rate
):

    plt.figure()
    plt.plot(seconds_5, response_5, marker='*', linestyle="None",)
    plt.plot(seconds_50, response_50, marker='x', linestyle="None",)
    plt.plot(seconds_500, response_500, marker='o', linestyle="None", markerfacecolor="none")
    plt.ylabel("Tempo médio de processamento (us)")
    plt.xlabel("Tempo de simulação (s)")
    plt.legend(["5 kB", "50 kB", "500 kB"])
    plt.title(f"Resultados para {req_rate} Req./S, N = 1000")
    plt.grid(True)
    plt.show()

    print(f'''
    Métricas para o teste realizado:    
    Req./s = {req_rate} req./s
    N = 1000
            |   AVG    |   STD    |   MED    |   MIN    |   MAX    |  H  |
    --------|----------|----------|
    5 kB    | {np.mean(response_5):6.0f}   |  {np.std(response_5):6.0f}  |  {np.median(response_5):6.0f}  |  {np.min(response_5):6.0f}  |  {np.max(response_5):6.0f}  |  {calculate_h(response_5):6.0f}
    --------|----------|----------|
    50 kB   |  {np.mean(response_50):6.0f}  |  {np.std(response_50):6.0f}  |  {np.median(response_50):6.0f}  |  {np.min(response_50):6.0f}  |  {np.max(response_50):6.0f}  |  {calculate_h(response_50):6.0f}
    --------|----------|----------|
    500 kB  |  {np.mean(response_500):6.0f}  |  {np.std(response_500):6.0f}  |  {np.median(response_500):6.0f}  |  {np.min(response_500):6.0f}  |  {np.max(response_500):6.0f}  |  {calculate_h(response_500):6.0f}
    --------|----------|----------|
    ''')

def plot_results_by_file_size(
        seconds_100,
        response_100,
        seconds_500,
        response_500,
        seconds_1000,
        response_1000,
        file_size
):
    plt.figure()
    plt.plot(seconds_100, response_100, marker='*', linestyle="None", )
    plt.plot(seconds_500, response_500, marker='x', linestyle="None", )
    plt.plot(seconds_1000, response_1000, marker='o', linestyle="None", markerfacecolor="none")
    plt.ylabel("Tempo médio de processamento (us)")
    plt.xlabel("Tempo de simulação (s)")
    plt.legend(["100 req./s", "500 req./s", "1000 req./s"])
    plt.title(f"Resultados para arquivo de tamanho {file_size} kB, N = 1000")

    plt.grid(True)
    plt.show()

    print(f'''
        Métricas para o teste realizado:    
        File Size = {file_size} kB
        N = 1000
                |   AVG    |   STD    |   MED    |   MIN    |   MAX    |  H  | 
        --------|----------|----------|
        100 r   | {np.mean(response_100):6.0f}   |  {np.std(response_100):6.0f}  |  {np.median(response_100):6.0f}  |  {np.min(response_100):6.0f}  |  {np.max(response_100):6.0f}  |  {calculate_h(response_100):6.0f}
        --------|----------|----------|
        500 rs   |  {np.mean(response_500):6.0f}  |  {np.std(response_500):6.0f}  |  {np.median(response_500):6.0f}  |  {np.min(response_500):6.0f}  |  {np.max(response_500):6.0f}  |  {calculate_h(response_500):6.0f}
        --------|----------|----------|
        1000 rs  |  {np.mean(response_1000):6.0f}  |  {np.std(response_1000):6.0f}  |  {np.median(response_1000):6.0f}  |  {np.min(response_1000):6.0f}  |  {np.max(response_1000):6.0f}  |  {calculate_h(response_1000):6.0f}
        --------|----------|----------|
        ''')

def calculate_h(values):
    N = len(values)
    std = np.std(values)

    conf = 0.95
    alpha = 1 - conf
    t_critical = scipy.stats.t.ppf(1-alpha/2, N-1)

    H = t_critical * std/ math.sqrt(N)

    return H

def aggregate_values(values):
    for v in values:
        v["ts"] = datetime.strptime(v["ts"],"%H:%M:%S.%f")

    #  Agrupa os valores pelo segundo do timestamp
    t0 = min(v["ts"] for v in values)

    by_millisecond = {}

    for v in values:
        millisecond = int((v["ts"] - t0).total_seconds() * 1000)

        by_millisecond.setdefault(millisecond, []).append(int(v["val"]))

    milliseconds = sorted(by_millisecond.keys())
    responses = [np.mean(by_millisecond[ms]) for ms in milliseconds] # retorna a média no segundo de simulação

    return milliseconds, responses


def results_by_request_rate():
    for i in (100, 500, 1000):
        values = {}
        seconds_5 = []
        responses_5 = []
        seconds_50 = []
        responses_50 = []
        seconds_500 = []
        responses_500 = []

        try:

            with(open(f'./data/{i}_5kb.json','r')) as f:
                values = json.load(f)

            seconds_5, responses_5 = aggregate_values(values)
        except FileNotFoundError:
            None

        try:
            with(open(f'./data/{i}_50kb.json','r')) as f:
                values = json.load(f)
            seconds_50, responses_50 = aggregate_values(values)
        except FileNotFoundError:
            None

        try:

            with(open(f'./data/{i}_500kb.json','r')) as f:
                values = json.load(f)

            seconds_500, responses_500 = aggregate_values(values)
        except FileNotFoundError:
            None

        plot_results_by_request_rate(seconds_5, responses_5, seconds_50, responses_50, seconds_500, responses_500, i)

def results_by_file_size():
    for fs in (5, 50, 500):
        values = {}
        seconds_100 = []
        responses_100 = []
        seconds_500 = []
        responses_500 = []
        seconds_1000 = []
        responses_1000 = []

        try:

            with(open(f'./data/100_{fs}kb.json', 'r')) as f:
                values = json.load(f)

            seconds_100, responses_100 = aggregate_values(values)
        except FileNotFoundError:
            None

        try:
            with(open(f'./data/500_{fs}kb.json', 'r')) as f:
                values = json.load(f)
            seconds_500, responses_500 = aggregate_values(values)
        except FileNotFoundError:
            None

        try:

            with(open(f'./data/1000_{fs}kb.json', 'r')) as f:
                values = json.load(f)

            seconds_1000, responses_1000 = aggregate_values(values)
        except FileNotFoundError:
            None

        plot_results_by_file_size(seconds_100, responses_100, seconds_500, responses_500, seconds_1000, responses_1000, fs)



results_by_request_rate()
results_by_file_size()