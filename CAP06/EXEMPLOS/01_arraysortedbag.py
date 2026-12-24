"""Capítulo 6 — ArraySortedBag como subclasse de ArrayBag, p. 151–153 (PDF p. 169–171).
Reúne __init__, __contains__, add e __add__, exatamente os métodos discutidos nesta seção.
"""
from pathlib import Path
import sys, importlib
cap5=Path(__file__).resolve().parents[2]/'CAP05'/'EXEMPLOS'; sys.path.insert(0,str(cap5))
ArrayBag=importlib.import_module('05_arraybag').ArrayBag

class ArraySortedBag(ArrayBag):
    def __init__(self, sourceCollection=None):
        ArrayBag.__init__(self, sourceCollection)
    def __contains__(self, item):
        left=0; right=len(self)-1
        while left<=right:
            midPoint=(left+right)//2
            if self.items[midPoint]==item: return True
            elif self.items[midPoint]>item: right=midPoint-1
            else: left=midPoint+1
        return False
    def add(self,item):
        if self.isEmpty() or item >= self.items[len(self)-1]:
            ArrayBag.add(self,item)
        else:
            targetIndex=0
            while item > self.items[targetIndex]: targetIndex+=1
            for i in range(len(self),targetIndex,-1): self.items[i]=self.items[i-1]
            self.items[targetIndex]=item
            self.size+=1
    def __add__(self,other):
        result=ArraySortedBag(self)
        for item in other: result.add(item)
        return result
