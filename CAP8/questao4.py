"""Capítulo 8 — Projeto 4: supermercado com várias filas de caixa."""

import random
from collections import deque


class Customer:
    def __init__(self, arrivalTime, serviceNeeded):
        self.arrivalTime = arrivalTime
        self.serviceNeeded = serviceNeeded
        self.remainingService = serviceNeeded

    @classmethod
    def generate(cls, probability, clock, averageServiceTime, rng):
        if rng.random() <= probability:
            return cls(clock, averageServiceTime)
        return None


class Cashier:
    def __init__(self):
        self.queue = deque()
        self.currentCustomer = None
        self.customersServed = 0
        self.totalWaitTime = 0

    def addCustomer(self, customer):
        self.queue.append(customer)

    def serveCustomers(self, clock):
        if self.currentCustomer is None and self.queue:
            self.currentCustomer = self.queue.popleft()
            self.totalWaitTime += clock - self.currentCustomer.arrivalTime
        if self.currentCustomer is not None:
            self.currentCustomer.remainingService -= 1
            if self.currentCustomer.remainingService == 0:
                self.customersServed += 1
                self.currentCustomer = None

    def waitingCount(self):
        return len(self.queue) + (1 if self.currentCustomer else 0)

    def report(self):
        averageWait = (self.totalWaitTime / self.customersServed
                       if self.customersServed else 0)
        return {
            "atendidos": self.customersServed,
            "restantes": self.waitingCount(),
            "espera_media": averageWait,
        }


class MarketModel:
    customerType = Customer

    def __init__(self, lengthOfSimulation, averageServiceTime,
                 probabilityOfNewArrival, numberOfCashiers, seed=None):
        if numberOfCashiers < 1:
            raise ValueError("é necessário pelo menos um caixa")
        self.length = lengthOfSimulation
        self.average = averageServiceTime
        self.probability = probabilityOfNewArrival
        self.cashiers = [Cashier() for _ in range(numberOfCashiers)]
        self.rng = random.Random(seed)

    def chooseCashier(self):
        return self.rng.choice(self.cashiers)

    def runSimulation(self):
        for clock in range(self.length):
            customer = self.customerType.generate(
                self.probability, clock, self.average, self.rng)
            if customer is not None:
                self.chooseCashier().addCustomer(customer)
            for cashier in self.cashiers:
                cashier.serveCustomers(clock)
        return [cashier.report() for cashier in self.cashiers]


if __name__ == "__main__":
    model = MarketModel(60, 3, 0.25, 4, seed=7)
    for number, report in enumerate(model.runSimulation(), 1):
        print(f"Caixa {number}:", report)
