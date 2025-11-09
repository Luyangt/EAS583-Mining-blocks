#!/bin/python
import hashlib
import os
import random

def mine_block(k, prev_hash, transactions):
    """
        k - Number of trailing zeros in the binary representation (integer)
        prev_hash - the hash of the previous block (bytes)
        rand_lines - a set of "transactions," i.e., data to be included in this block (list of strings)

        Complete this function to find a nonce such that 
        sha256( prev_hash + rand_lines + nonce )
        has k trailing zeros in its *binary* representation
    """
    if not isinstance(k, int) or k < 0:
        print("mine_block expects positive integer")
        return b'\x00'

    # TODO your code to find a nonce here
    nonce_int = 0
    target = 1 << k

    while True:
        current_nonce_bytes = str(nonce_int).encode('utf-8')
        
        m = hashlib.sha256()
        m.update(prev_hash)
        
        for tx in transactions:
            m.update(tx.encode('utf-8'))
            
        m.update(current_nonce_bytes)
        
        block_hash_bytes = m.digest()
        hash_as_int = int.from_bytes(block_hash_bytes, byteorder='big')
        
        if hash_as_int % target == 0:
            nonce = current_nonce_bytes
            break
            
        nonce_int += 1

    assert isinstance(nonce, bytes), 'nonce should be of type bytes'
    return nonce


def get_random_lines(filename, quantity):
    """
    This is a helper function to get the quantity of lines ("transactions")
    as a list from the filename given. 
    Do not modify this function
    """
    lines = []
    try:
        with open(filename, 'r') as f:
            for line in f:
                lines.append(line.strip())
    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Using dummy transactions.")
        lines = ["dummy transaction 1", "dummy transaction 2"]

    if not lines:
        print("Error: File is empty. Using dummy transactions.")
        lines = ["dummy transaction 1", "dummy transaction 2"]

    random_lines = []
    # Ensure quantity is not larger than available lines
    num_available_lines = len(lines)
    for x in range(quantity):
        random_lines.append(lines[random.randint(0, num_available_lines - 1)])
    return random_lines


if __name__ == '__main__':
    # This code will be helpful for your testing
    filename = "bitcoin_text.txt"
    num_lines = 10 # The number of "transactions" included in the block

    # The "difficulty" level. For our blocks this is the number of Least Significant Bits
    # that are 0s. For example, if diff = 5 then the last 5 bits of a valid block hash would be zeros
    # The grader will not exceed 20 bits of "difficulty" because larger values take to long
    diff = 20

    # Added a dummy prev_hash to make the test runnable
    prev_hash_for_test = b"0000000000000000000000000000000000000000000000000000000000000000"
    transactions = get_random_lines(filename, num_lines)
    
    print(f"Starting miner with difficulty k={diff}... (This may take a while)")
    nonce = mine_block(diff, prev_hash_for_test, transactions)
    print(f"Nonce found: {nonce}")