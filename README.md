# Prefix Remainders

Batch exact prefix products with different moduli. Python 3.9+, no external
dependencies. Useful when a product eventually grows much larger than any
one modulus and you need many distinct prefix lengths.

    >>> from prefix_remainders import prefix_remainders
    >>> prefix_remainders([2, 3, 5, 7], [(4, 11), (0, 4), (2, 10), (4, 8)])
    [1, 1, 6, 2]
    >>> prefix_remainders([2, 0, -3], [(0, 9), (1, 6), (2, 9)], initial=-1)
    [8, 4, 0]

Each request (k, m) means initial times the product of the first k inputs,
modulo m. Initial defaults to one. Inputs are integers; a valid endpoint is
between zero and the input length inclusive, and a modulus is positive.
Duplicates, shared divisors, zeros and negative factors are supported.
Outputs follow request order.

The algorithm groups identical endpoints, then builds balanced trees of
integer block products and modulus products. Each node receives the product
preceding its interval modulo all request moduli in that interval. The
left child inherits that product; the right child also multiplies by the
left subtree's factors. At every level a child modulus divides the parent
modulus, so reductions are exact. No modular inverses are needed.

For n factors, q requests and d distinct endpoints, construction uses
O(n + q + d log d) operations excluding integer bit complexity. Tree storage
is O(n + q) integer objects, not machine words: products may be large.
Huge input bit lengths, many repeated moduli or few queries can favor a
simple streaming loop instead. Bound untrusted inputs.

Run both checks from this directory:

    python -m unittest
    python -m doctest README.md prefix_remainders.py

MIT licensed.
