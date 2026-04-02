import time

sentence = "Python programming is fun"

print("Type the following sentence:")
print(sentence)

input("Press Enter when you are ready...")

start_time = time.time()

typed = input("Start typing: ")

end_time = time.time()

time_taken = end_time - start_time

print("Time taken:", time_taken, "seconds")

if typed == sentence:
    print("Correct typing!")
else:
    print("There were typing mistakes.")