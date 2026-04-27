#!/usr/local/python/3.12.1/bin/python3
from scipy.stats import binom
import math

n = int(input("Enter N (Trials)"))
k = int(input("Enter K (Success)")) 
p = float(input("Enter P (Probability 0~1)")) 


def Combinations(n,k):
    return math.comb(n,k)

def Bionomial(n, k, p):
    pmf_val = binom.pmf(k, n, p) # P(X = k)
    cdf_val = binom.cdf(k, n, p) # P(X <= K)
    mean = binom.mean(n,p)
    var = binom.var(n,p)


    print(f"PMF P(X = {k}): {pmf_val:.4f}")
    print(f"CDF P(X ≤ {k}): {cdf_val:.4f}")
    print(f"Mean: {mean:.4f}")
    print(f"Variance: {var:.4f}")

    #probability distributation table?

Bionomial(n, k, p)





