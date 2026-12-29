let goHome = document.getElementById('homeButton');
let askForm = document.getElementById('ask-form');
let quizBox = document.getElementById('quiz-box');
let questionNum = document.getElementById('question-num');
let question = document.getElementById('question');
let answerBox = document.getElementById('answer-choices');
let QA = null //Starting off Q&A as null so that we can later edit the value of Q&A or at least use it on a global scale within our code
let count = 0; //We will do this to make count editable on a global scale in our javascript file
let back = document.getElementById('back');
let next = document.getElementById('next');
let submission = document.getElementById('submit-form');
let score = 0;
let resultsPage = document.getElementById('answer-rerun'); //We will store the list of answers in the results page here
let scoreBoard = document.getElementById('score-board');
let resultOverlay = document.getElementById('results-overlay')
let quizOverlay = document.getElementById('quiz-overlay')
let closePop = document.getElementById('closePopup')
let retry = document.getElementById('retryQuiz')



//This will allow users to close out of the pop up window
closePop.addEventListener('click', () => {
  if(resultOverlay.classList.contains('active')){
    resultOverlay.classList.remove('active');
  }
})

//This will allow users to take another test
retry.addEventListener('click', () => {
  answerBox.innerHTML = "";
  resultsPage.innerHTML = "";
  QA = null;
  count = 0;
  score = 0;

  askForm.requestSubmit();
  if(resultOverlay.classList.contains('active')){
    resultOverlay.classList.remove('active');
  }

  if(quizOverlay.classList.contains('active')){
    resultOverlay.classList.remove('active');
  }
})

next.addEventListener('click', async(e) => {
        changeQuestion(e);
})

back.addEventListener('click', (e) => {
        changeQuestion(e);
})


//Users can go back to the homepage via the home button
homeButton.addEventListener('click', () => {
    window.location.href = "/";
})


askForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    //We want our quiz box to only show when their is a provided answer, so keep the box hidden until our AI gives us back an answer
    if(!quizBox.classList.contains('hide')){
        quizBox.classList.add('hide');
    }

    if(!quizOverlay.classList.contains('active')){
        quizOverlay.classList.remove('active');
    }
    formData = new FormData(askForm)
    //Our way of sending the users question to our backend so that it can forward it to our AI for a response
    const response = await fetch('/get-quiz-content', {
                    method: 'POST',
                    body: formData //We have to send the backend raw formData
    });

    let data = await response.json();
    //Making sure that we both got a response and that the response is not empty
    if(data.success && data.message.length > 0){
       count = 0; //Start the count of at zero whenever we generate a new quiz
       let answerCount = 1; //Count off each question
       QA = data.message;
        //We will use Q&A to be the store house for all our questions and answers that we have

       //We are going to use dummy data to preserve our API calls
       test_data = [
    {
      "question": "Which organelle is primarily responsible for producing ATP in eukaryotic cells?",
      "answers": [
        "Nucleus",
        "Mitochondrion",
        "Ribosome",
        "Golgi apparatus"
      ],
      "correctIndex": 1,
      "explanation": "Mitochondria produce most of the cell's ATP through cellular respiration.",
      "answerStatus": "pending"
    },
    {
      "question": "Which base pairs with adenine in DNA?",
      "answers": [
        "Cytosine",
        "Guanine",
        "Thymine",
        "Uracil"
      ],
      "correctIndex": 2,
      "explanation": "In DNA, adenine pairs with thymine. Uracil replaces thymine in RNA.",
      "answerStatus": "pending"
    },
    {
      "question": "What gas do plants take in during photosynthesis?",
      "answers": [
        "Carbon dioxide",
        "Oxygen",
        "Nitrogen",
        "Hydrogen"
      ],
      "correctIndex": 0,
      "explanation": "Plants use carbon dioxide and water, with light energy, to make glucose and release oxygen.",
      "answerStatus": "pending"
    },
    {
      "question": "Which type of cell division produces gametes?",
      "answers": [
        "Mitosis",
        "Binary fission",
        "Budding",
        "Meiosis"
      ],
      "correctIndex": 3,
      "explanation": "In animals, meiosis produces gametes with half the usual number of chromosomes.",
      "answerStatus": "pending"
    },
    {
      "question": "Which blood cells are mainly responsible for carrying oxygen?",
      "answers": [
        "White blood cells",
        "Red blood cells",
        "Platelets",
        "Plasma cells"
      ],
      "correctIndex": 1,
      "explanation": "Red blood cells contain hemoglobin, which binds and transports oxygen.",
      "answerStatus": "pending"
    }
  ]
       questionNum.textContent = `Question number: ${count + 1}`;
       question.textContent = QA[count].question //We will load up the question using this method

       //We will traverse the answers pertaining to the specific question in order to display each option
       for(val in QA[count].answers){
            let radioElement = document.createElement('input')
            let label = document.createElement('label')
            let div = document.createElement('div')
            div.class = 'answer-pair';
            radioElement.type = 'radio';
            radioElement.id = answerCount;
            radioElement.name = "answer";
            radioElement.value = QA[count].answers[answerCount-1];
            label.htmlFor = radioElement.name;
            label.textContent = QA[count].answers[answerCount-1];
            div.appendChild(radioElement)
            div.appendChild(label)
            answerBox.appendChild(div)
            answerCount++; //We want to make sure that we keep switching out the answer for each go round
       }

        if(!quizOverlay.classList.contains('active')){
            quizOverlay.classList.add('active');
        }

        //Remove the hide class if an answer has been given
        if(quizBox.classList.contains('hide')){
            quizBox.classList.remove('hide')
        }



    } else {
        alert('We unfortunately can not process an answer for your question at this time, please try again next time')
    }
})

//This function will handle the logic regarding the switching of questions
function changeQuestion(e){
    if(e.target.id == "next"){
        if((count + 1) <= (QA.length - 1)){
            //We will make sure to save the selected answer choice that the user has made, so that when they go back
            //To the question, it will show their most recent answer
            const selected = document.querySelector('input[name="answer"]:checked');
            let chosen = null;
            if(selected){
                QA[count].answerStatus = selected.id - 1; //This will allow us to get the positioning of the selected value within our json data
            }
            count++;


           questionNum.textContent = `Question number: ${count + 1}`;
           question.textContent = QA[count].question //We will load up the question using this method
           answerBox.innerHTML = "" //We need to make sure that we recent the answer list every time we change the question so that we can repopulate it
           var answerCount = 1;
           //Checking to see if the user has previously answered this question, if they have, we will select it again for them
           if(QA[count].answerStatus != "pending"){
               chosen = QA[count].answerStatus;
           }

           //We will traverse the answers pertaining to the specific question in order to display each option
           for(val in QA[count].answers){
                let radioElement = document.createElement('input')
                let label = document.createElement('label')
                let div = document.createElement('div')
                div.class = 'answer-pair';
                radioElement.type = 'radio';
                radioElement.id = answerCount;
                radioElement.name = "answer";
                radioElement.value = QA[count].answers[answerCount-1];
                label.htmlFor = radioElement.name;
                label.textContent = QA[count].answers[answerCount-1];
                div.appendChild(radioElement)
                div.appendChild(label)
                if((answerCount-1) == chosen){
                    radioElement.checked = true; //We want to mark the answer the user has already selected
                }
                answerBox.appendChild(div)
                answerCount++; //We want to make sure that we keep switching out the answer for each go round
           }

        }
    } else {
        if((count - 1) >= 0){
            //We will make sure to save the selected answer choice that the user has made, so that when they go back
            //To the question, it will show their most recent answer
            const selected = document.querySelector('input[name="answer"]:checked');
            chosen = null;

            //Only set the status if the user did select a value
            if(selected){
                QA[count].answerStatus = selected.id - 1; //This will allow us to get the positioning of the selected value within our json data
            }
            count--;

           questionNum.textContent = `Question number: ${count + 1}`;
           question.textContent = QA[count].question //We will load up the question using this method
           answerBox.innerHTML = "" //We need to make sure that we recent the answer list every time we change the question so that we can repopulate it
           var answerCount = 1;

           //Checking to see if the user has previously answered this question, if they have, we will select it again for them
           if(QA[count].answerStatus != "pending"){
               chosen = QA[count].answerStatus;
           }

           //We will traverse the answers pertaining to the specific question in order to display each option
           for(val in QA[count].answers){
                let radioElement = document.createElement('input')
                let label = document.createElement('label')
                let div = document.createElement('div')
                div.class = 'answer-pair';
                radioElement.type = 'radio';
                radioElement.id = answerCount;
                radioElement.name = "answer";
                radioElement.value = QA[count].answers[answerCount-1];
                label.htmlFor = radioElement.name;
                label.textContent = QA[count].answers[answerCount-1];
                div.appendChild(radioElement)
                div.appendChild(label)
                if((answerCount-1) == chosen){
                    radioElement.checked = true; //We want to mark the answer the user has already selected
                }
                answerBox.appendChild(div)
                answerCount++; //We want to make sure that we keep switching out the answer for each go round
           }

        }
    }
}

//This will handle the quiz submission
submission.addEventListener('click', (e) =>{
    e.preventDefault();
    let results = []
    let correctAmount = 0; //We will count how many they got correct using this
    let proceed = true;
    if(quizOverlay.classList.contains('active')){
        quizOverlay.classList.remove('active');
    }
    for(val in QA){
        console.log(val);
        console.log(QA);
        if(QA[val].answerStatus == "pending"){
            //We will confirm with the user if they would like to continue with their submission or would they rather go back to answering the missing question
            const selected = document.querySelector('input[name="answer"]:checked'); //Since our code will set the status for every question answered besides the last answered question, we will use this as one final check
            if(selected){
                 QA[count].answerStatus = selected.id - 1;
            } else {
                const confirmed = confirm("You have not yet answered all of the questions...are you sure you want to submit");
                 if(confirmed){
                    break;
                 } else {
                    proceed = false;
                    break;
                 }
            }
        } else {
        //We will check every question to see if the user got the question right
            if(QA[val].answerStatus == QA[val].correctIndex){
                correctAmount ++;
                results.push(true); //We will keep an array that shows whether or not the user got the answer right for each question
            } else {
                results.push(false) //If they got it wrong, then we will note it in our result list
            }
        }
    }
     if(proceed == true){
            score = ((correctAmount / QA.length) * 100).toFixed(2)
            console.log(score);

            //We will update our popup page with the results of the users quiz
            scoreBoard.querySelector('h1').textContent = `${score}%`;
            for(val in QA){
                let answerBox = document.createElement('div');
                answerBox.classList.add('answer-box')

                //Our response will look a little different depending on whether or not the user got the question right
                if(results[val]){
                    answerBox.innerHTML= `
                    <h3>${Number(val) + 1}: ${QA[val].question}</p>
                    <h4 class="correct">Your answer: ${QA[val].answers[QA[val].answerStatus]}</h4>
                    <p>${QA[val].explanation}</p>
                    `
                } else {
                    answerBox.innerHTML= `
                        <h3>${Number(val) + 1}: ${QA[val].question}</p>
                        <h4 class="incorrect">Your answer: ${QA[val].answers[QA[val].answerStatus]}</h4>
                        <h4 class="correct">Correct answer: ${QA[val].answers[QA[val].correctIndex]}</h4>
                        <p>${QA[val].explanation}</p>
                    `
                }
                resultsPage.appendChild(answerBox);
            }
            if(!resultOverlay.classList.contains('active')){
                resultOverlay.classList.add('active')
            }

     }
})