S=input("Enter a word : ")
S1=input("Enter a word : ")
if len(S)!=len(S1) or S==S1:
    print("Not Anagram")
else:
    if set(S.lower())==set(S1.lower()):
        print("Anagram")
      