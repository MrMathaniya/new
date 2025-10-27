sentence=input("Enter a sentence:")
words=sentence.split()
count={}
for word in words:
    count[word]=count.get(word,0)+1
for word in sorted(count, key=count.get, reverse=True):
    print(word,":-",count[word])
