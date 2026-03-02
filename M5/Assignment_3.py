# Hash function implementation
def hash_function(k, i):
    # use given hash equation
    return (k + i**3) % 10

# Hash table initialization
hash_table = [-1] * 10

# Keys to Insert
keys = [15, 27, 5, 12, 35]

# Collision Resolution
#  loop through keys and insert them into hash table
for key in keys:
    i = 0
    # create loop to find an empty place for the key
    while True:
        # get index using hash function and check if it is empty
        index = hash_function(key, i)
        # if empty then insert key and break the loop
        if hash_table[index] == -1:
            hash_table[index] = key
            print(f"Inserted key {key} at index {index}")
            break
        # if not empty then print collision message and increment i
        else:
            print(f"Collision occurred for the key {key} at index {index}, incrementing with i={i+1}")
            i += 1
    print("Hash table indices: ", list(range(10)))
    print("Hash table values:  ", hash_table)

