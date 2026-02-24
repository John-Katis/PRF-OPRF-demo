# PRF - OPRF demonstration

Contents:

1. [THIS REPO](#this-repo)
2. [HOW TO RUN](#how-to-run)
3. [PRF](#prf-scheme)
4. [OPRF](#oprf-scheme)

## This repo

Contains a demonstation of a simple PRF and OPRF, with times and local computation for comparisons. The local computation is not realistic, but is used to showcase how the online communication of such protocols represents the majority of the time overhead.

The demo is created in 4 python files:

- setup.py: generates a random key for the server
- helpers.py: contains hash functions, communication methods, inversion, the PRF evaluation and a randomness generator
- server.py: exposes `port 9000` for the user to connect. Can handle both PRF and OPRF cases in the same function
- user.py: implements the PRF and OPRF with communication as well as the equivalent, local-only implementations

There are 4 demonstations that can be run:

- Local PRF
- Local OPRF
- Network PRF
- Network OPRF

## How to run

Note that you don't have to run the setup in this demo, each scenario calls it as needed.

### Local PRF

1 console:

```console
your_user\OPRF demo> python user.py --mode prf_local
```

### Local OPRF

1 console:

```console
your_user\OPRF demo> python user.py --mode oprf_local
```

### Network PRF

2 consoles:

Server

```console
your_user\OPRF demo> python server.py
```

User

```console
your_user\OPRF demo> python user.py --mode prf_network
```

There are 2 more flags for the user:

- `--msg msg_string`: accepts any message
    - default: hello
- `--delay int`: accepts an integer that represents the whole roundtrip time

Full usage example:

```console
your_user\OPRF demo> python user.py --mode prf_network --msg bye --delay 100
```


### Network OPRF

2 consoles:

Server

```console
your_user\OPRF demo> python server.py
```

User

```console
your_user\OPRF demo> python user.py --mode oprf_network
```

There are 2 more flags for the user:

- `--msg msg_string`: accepts any message
    - default: hello
- `--delay int`: accepts an integer that represents the whole roundtrip time

Full usage example:

```console
your_user\OPRF demo> python user.py --mode oprf_network --msg bye --delay 100
```

## PRF scheme

Server holds key k

User holds input x

__PRF = H(x + k)__, where H is a hash function

## OPRF scheme

![2 hash OPRF](./images/2%20hash%20OPRF.png)