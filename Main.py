## Quiz logic 
## Quiz Rules
print ("Hello there!")
print ("Do you think you're smart?")
print("let's find it out !")
## defining var ill need 
level =("easy", "medium", "hard")
score=0
questIndex=0
user_answer=""
## easy q 
Easy_questions =("how many elements are there in the periodic table?", #118
                 "What's the biggest planet in the solar system?",#jupyter
                 "what's the smallest country in the world?",
                 "what' the most abundant gas in earth's atmosphere?",
                  "How many bones do we have in an ear?",#3
                  "Which country has won the most World Cups?"# brazil
)
Hard_questions=(
              "An element forms a -2 ion and has an electron configuration of 3s² 3p⁶. What is the atomic number of the neutral atom?",
              "What phenomenon causes the apparent rettrogade motion of planets when observed from Earth?",
              " Which country is the largest producer of coffee in the world ?",# Brazil
              "What type of plate boundary is responsible for forming thee Hemalayan mountain range?",# convergent boundary
              "What organelle is called the powerhouse of the cell?",#Mitochondrion
              "How many players are on the field for one team in rugby ?"#15
)
Med_questions=( "If an atom has 13 electrons, how many shells will have electrons??",
               "Which planet has a day longer than its year?",#3
                "How many countries were in the soviet union?",#15
                "What percentage of Earth's atmosphere is made up of Oxygen? Roughly?",#21
                "How many pairs of chromosomes are found in the human body?",#23
                "Which sport is famous for the Tour de France?"#cycling
            

)

# options tuple
Easy_options= (
              ("A. 108", "B. 118", "C. 128", "D. 138"),
              ("A. Jupiter", "B. Saturn", "C. Neptune", "D. Uranus"),
              ("A. Vatican City", "B. Monaco", "C. Nauru", "D. Tuvalu"),
              ("A. Oxygen", "B. Nitrogen", "C. Carbon Dioxide", "D. Hydrogen"),
              ("A. 2", "B. 3", "C. 4", "D. 5"),
              ("A. Germany", "B. Italy", "C. Brazil", "D. Argentina")
                )
Med_options=(
              ("A. 2", "B. 3", "C. 4", "D. 5"),
              ("A. Mercury", "B. Venus", "C. Mars", "D. Jupiter"),
              ("A. 12", "B. 13", "C. 14", "D. 15"),
              ("A. 21%", "B. 31%", "C. 41%", "D. 51%"),
              ("A. 22", "B. 23", "C. 24", "D. 25"),
              ("A. Cycling", "B. Swimming", "C. Running", "D. Skiing")
)
Hard_options=(
              ("A. 10", "B. 12", "C. 14", "D. 16"),
              ("A. Retrograde motion", "B. Prograde motion", "C. Orbital motion", "D. Rotational motion"),
              ("A. Colombia", "B. Brazil", "C. Vietnam", "D. Ethiopia"),
              ("A. Divergent boundary", "B. Convergent boundary", "C. Transform boundary", "D. Subduction zone"),
              ("A. Nucleus", "B. Mitochondrion", "C. Ribosome", "D. Endoplasmic reticulum"),
              ("A. 11", "B. 13", "C. 15", "D. 17")
)
# solutions
solution=("B", "A", "A", "B", "B", "C", 
          "B", "A", "D", "A", "B", "C",
            "B", "A", "B", "B", "B", "A"
          )
level =input("choose a level between Easy , Medium and Hard > ").lower()
questIndex=0
if level == "easy" :
    questions = Easy_questions
    options=Easy_options
    for q in questions:
        print (q)
        option=Easy_options[questIndex]
        print (option)
    ##questIndex+=1
        user_answer=input("Choose your answer from (A,B,C,D)").upper()
        if user_answer==solution[questIndex]:
         print ("Good job! correct answer")
         score+=1
        else:
         print ("Incorrect ! the correct answer is ",solution [questIndex])
    questIndex+=1 

elif level == "medium" :
    questions = Med_questions
    options=Med_options
    for q in questions:
        print(q)
        option=Med_options[questIndex]
        print (option)
    ##questIndex+=1
    user_answer=input("Choose your answer from (A,B,C,D)").upper()
    if user_answer==solution[questIndex]:
        print ("Good job! correct answer")
        score+=1
    else:
        print ("Incorrect ! the correct answer is ",solution [questIndex])
    questIndex+=1
elif level == "hard" :
    questions = Hard_questions
    options=Hard_options
    for q in questions:
        print (q)
        option=Hard_options[questIndex]
        print (option)
    ##questIndex+=1
    user_answer=input("Choose your answer from (A,B,C,D)").upper()
    if user_answer==solution[questIndex]:
        print ("Good job! correct answer")
        score+=1
    else:
        print ("Incorrect ! the correct answer is ",solution [questIndex])
    questIndex+=1
else:
    print ("error, please enter one of the 3 levels")

## results 
score = score/ len(questions)*100
print(f"Your score is {score:.2f}%")


