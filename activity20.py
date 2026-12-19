anime = []

isCont = True

while isContinuing:
    answer = input("Do you want to add a title of an anime (YES/NO): ") == "YES"
    if answer == True:
        title = input("Enter the title of an anime: ")
        anime.append(title)
        print(anime)
      
    else:
        isCont = False
        print(anime)
