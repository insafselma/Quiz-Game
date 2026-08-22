let score = 0;
let questIndex = 0;
let level = "";

let EasyQuestions = [ "how many elements are there in the periodic table?", "What's the biggest planet in the solar system?", "what's the smallest country in the world?", "what' the most abundant gas in earth's atmosphere?", "How many bones do we have in an ear?", "Which country has won the most World Cups?" ];
let Easyoptions=[["A. 108", "B. 118", "C. 128", "D. 138"], ["A. Jupiter", "B. Saturn", "C. Neptune", "D. Uranus"], ["A. Vatican City", "B. Monaco", "C. Nauru", "D. Tuvalu"], ["A. Oxygen", "B. Nitrogen", "C. Carbon Dioxide", "D. Hydrogen"], ["A. 2", "B. 3", "C. 4", "D. 5"], ["A. Germany", "B. Italy", "C. Brazil", "D. Argentina"]];
let EasySolutions = ["B", "A", "A", "B", "B", "C"];

let MedQuestions =["If an atom has 13 electrons, how many shells will have electrons??","Which planet has a day longer than its year?", "How many countries were in the soviet union?", "What percentage of Earth's atmosphere is made up of Oxygen? Roughly?", "How many pairs of chromosomes are found in the human body?", "Which sport is famous for the Tour de France?" ];
let MediumOptions=[["A. 2", "B. 3", "C. 4", "D. 5"],
              ["A. Mercury", "B. Venus", "C. Mars", "D. Jupiter"],
              ["A. 12", "B. 13", "C. 14", "D. 15"],
              ["A. 21%", "B. 31%", "C. 41%", "D. 51%"],
              ["A. 22", "B. 23", "C. 24", "D. 25"],
              ["A. Cycling", "B. Swimming", "C. Running", "D. Skiing"]];
let MedSolutions = ["B", "B", "D", "A", "B", "D"];

let HardQuestions=["An element forms a -2 ion and has an electron configuration of 3s² 3p⁶. What is the atomic number of the neutral atom?","What phenomenon causes the apparent rettrogade motion of planets when observed from Earth?" , " Which country is the largest producer of coffee in the world ?","What type of plate boundary is responsible for forming thee Hemalayan mountain range?", "What organelle is called the powerhouse of the cell?","How many players are on the field for one team in rugby ?"];
let HardOptions=[ ["A. 10", "B. 12", "C. 14", "D. 16"],
              ["A. Retrograde motion", "B. Prograde motion", "C. Orbital motion", "D. Rotational motion"],
              ["A. Colombia", "B. Brazil", "C. Vietnam", "D. Ethiopia"],
              ["A. Divergent boundary", "B. Convergent boundary", "C. Transform boundary", "D. Subduction zone"],
              ["A. Nucleus", "B. Mitochondrion", "C. Ribosome", "D. Endoplasmic reticulum"],
              ["A. 11", "B. 13", "C. 15", "D. 17"]];
let HardSolutions = ["B", "A", "B", "B", "B", "A"];

function getData(){
    if(level === "easy") return { questions: EasyQuestions, options: Easyoptions, solutions: EasySolutions };
    if(level === "medium") return { questions: MedQuestions, options: MediumOptions, solutions: MedSolutions };
    if(level === "hard") return { questions: HardQuestions, options: HardOptions, solutions: HardSolutions };
}

function showQuest(questions){
    let CurrentQuestions = questions[questIndex];
    document.getElementById("question").innerText = CurrentQuestions;
}

function btnClick(options){
    let CurrentOptions = options[questIndex];
    let Optionbox = document.getElementById("options");
    Optionbox.innerHTML = "";
    for (let i = 0; i < CurrentOptions.length; i++){
        let OptionBtn = document.createElement("button");
        OptionBtn.innerText = CurrentOptions[i];
        OptionBtn.onclick = function() { CheckAnswer(CurrentOptions[i]) };
        Optionbox.appendChild(OptionBtn);
    }
}

function CheckAnswer(userInput){
    let answer = userInput.charAt(0);
    let data = getData();
    if (answer === data.solutions[questIndex]){
        alert("Good job ! your answer is correct");
        score += 1;
    } else {
        alert("Oops!, your answer is incorrect.");
    }
    questIndex += 1;
    if (questIndex < 6){
        renderQuestion(); // show next question, same level
    } else {
        let finalScore = score / 6 * 100;
        alert("Game Over! Score: " + finalScore);
    }
}

function renderQuestion(){
    let data = getData();
    showQuest(data.questions);
    btnClick(data.options);
}

// Called only by the level buttons — starts a brand new quiz
function start(selectedLevel){
    document.getElementById("level").style.display = "none";
    document.getElementById("intro").style.display = "none";
    document.getElementById("game").style.display="block";
    level = selectedLevel;
    questIndex = 0;
    score = 0;
    renderQuestion();
}
