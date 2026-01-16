import random
capital = 1000
historical_prices = [-1.2, 3.4, -0.8, 2.1, -2.5, 1.7, -0.3, 5.8, -1.1, 3.5]
generations = 10
mutation_rate = 0.05


def generate_population(size):
    populationlist = []
    for _ in range(size):
        strategy = {
            "tradeloss": round(random.uniform(1, 7), 1),
            "profit": round(random.uniform(1, 7), 1),
            "totalsize": round(random.uniform(10, 30), 1)
        }
        populationlist.append(strategy)
        # print(populationlist)
        # print(strategy)
    # print(populationlist)
    return populationlist

def fitness(strategy):
    tradingbalance = capital
    for temp in historical_prices:
        trade = tradingbalance * (strategy['totalsize'] / 100)
        if temp <= -strategy['tradeloss']:
            loss_amount = trade * (strategy['tradeloss'] / 100)
            tradingbalance -= loss_amount
        elif temp >= strategy['profit']:
            profit = trade * (strategy['profit'] / 100)
            tradingbalance += profit
    result = tradingbalance - capital    
    return result

def crossover(parent1, parent2):
    split = random.randint(1, 2)
    # print("####", split)
    child = {}
    keys = list(parent1.keys())
    # print(keys)
    for i in range(split):
        # print(child[keys[i]])
        child[keys[i]] = parent1[keys[i]]

    for i in range(split, len(keys)):
        child[keys[i]] = parent2[keys[i]]
    # print(child)
    return child

def mutate(strategy):
    if random.random() < mutation_rate:
        key = random.choice(list(strategy.keys()))
        strategy[key] += random.uniform(-0.5, 0.5)

def sort_population_by_fitness(population):
    
    return sorted(population, key=fitness, reverse=True)

def main_algorithm():
    global population
    for genes in range(generations):  
        population = sort_population_by_fitness(population)  
        # print(population)
        new_population = [population[0], population[1]]
        print(new_population[0])
        while len(new_population) < len(population):
            parent1 = population[0]
            parent2 = population[1]
            child = crossover(parent1, parent2)
            # print(child)
            mutate(child)
            new_population.append(child)
        population = new_population
        # print(population[0])
    best_strategy = population[0]
    # print(best_strategy)
    return best_strategy, fitness(best_strategy)
population = generate_population(random.randint(7,10))
best_strategy, profit = main_algorithm()
# print("Best Strategy:", best_strategy)
# print("Final Profit:", round(profit, 2))
