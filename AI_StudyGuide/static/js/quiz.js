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
    /*formData = new FormData(askForm)
    //Our way of sending the users question to our backend so that it can forward it to our AI for a response
    const response = await fetch('/get-quiz-content', {
                    method: 'POST',
                    body: formData //We have to send the backend raw formData
    });

    let data = await response.json();*/
    if(true){
       count = 0; //Start the count of at zero whenever we generate a new quiz
       let answerCount = 1; //Count off each question
       //QA = data.message; //We will use Q&A to be the store house for all our questions and answers that we have

       //We are going to use dummy data to preserve our API calls
       QA = [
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
            radioElement.id = `answer${answerCount}`;
            radioElement.name = "answer";
            radioElement.value = QA[count].answers[answerCount-1];
            label.htmlFor = radioElement.name;
            label.textContent = QA[count].answers[answerCount-1];
            div.appendChild(radioElement)
            div.appendChild(label)
            answerBox.appendChild(div)
            answerCount++; //We want to make sure that we keep switching out the answer for each go round
       }

        //Remove the hide class if an answer has been given
        if(quizBox.classList.contains('hide')){
            quizBox.classList.remove('hide')
        }

        next.addEventListener('click', async(e) => {
            changeQuestion(e);
        })

        back.addEventListener('click', (e) => {
            changeQuestion(e);
        })

    } else {
        alert('We unfortunately can not process an answer for your question at this time, please try again next time')
    }
})

//This function will handle the logic regarding the switching of questions
function changeQuestion(e){
    if(e.target.id == "next"){
        if((count + 1) <= (QA.length - 1)){
            count++;

           questionNum.textContent = `Question number: ${count + 1}`;
           question.textContent = QA[count].question //We will load up the question using this method
           answerBox.innerHTML = "" //We need to make sure that we recent the answer list every time we change the question so that we can repopulate it
           var answerCount = 0;

           //We will traverse the answers pertaining to the specific question in order to display each option
           for(val in QA[count].answers){
                let radioElement = document.createElement('input')
                let label = document.createElement('label')
                let div = document.createElement('div')
                div.class = 'answer-pair';
                radioElement.type = 'radio';
                radioElement.id = `answer${answerCount}`;
                radioElement.name = "answer";
                radioElement.value = QA[count].answers[answerCount-1];
                label.htmlFor = radioElement.name;
                label.textContent = QA[count].answers[answerCount-1];
                div.appendChild(radioElement)
                div.appendChild(label)
                answerBox.appendChild(div)
                answerCount++; //We want to make sure that we keep switching out the answer for each go round
           }

        }
    } else {
        if((count - 1) >= 0){
            count--;

           questionNum.textContent = `Question number: ${count + 1}`;
           question.textContent = QA[count].question //We will load up the question using this method
           answerBox.innerHTML = "" //We need to make sure that we recent the answer list every time we change the question so that we can repopulate it
           var answerCount = 1;

           //We will traverse the answers pertaining to the specific question in order to display each option
           for(val in QA[count].answers){
                let radioElement = document.createElement('input')
                let label = document.createElement('label')
                let div = document.createElement('div')
                div.class = 'answer-pair';
                radioElement.type = 'radio';
                radioElement.id = `answer${answerCount}`;
                radioElement.name = "answer";
                radioElement.value = QA[count].answers[answerCount-1];
                label.htmlFor = radioElement.name;
                label.textContent = QA[count].answers[answerCount-1];
                div.appendChild(radioElement)
                div.appendChild(label)
                answerBox.appendChild(div)
                answerCount++; //We want to make sure that we keep switching out the answer for each go round
           }

        }
    }
}