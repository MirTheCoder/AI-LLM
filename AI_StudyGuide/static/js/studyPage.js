//let answerBox = document.getElementById('answer-box');
let askForm = document.getElementById('ask-form');
let flash = document.getElementById('flash-card-button')

//We are adding a listener here that will allow us to obtain the users questions
/*askForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    answerBox.innerHTML = ''; //For our testing phase, we wanna make sure that we clear our answer box every time we submit a new question

    //We want our answer box to only show when their is a provided answer, so keep the box hidden until our AI gives us back an answer
    if(!answerBox.classList.contains('hide')){
        answerBox.classList.add('hide');
    }
    formData = new FormData(askForm)
    //Our way of sending the users question to our backend so that it can forward it to our AI for a response
    const response = await fetch('/askTeach', {
                    method: 'POST',
                    body: formData //We have to send the backend raw formData
    });

    let data = await response.json();
    if(data.success){
        //By doing this, we will add the
        let tag = document.createElement('h3')
        tag.textContent = data.message;
        tag.classList.add('answerText');
        answerBox.appendChild(tag);

        //Remove the hide class if an answer has been given
        if(answerBox.classList.contains('hide')){
            answerBox.classList.remove('hide')
        }

    } else {
        alert('We unfortunately can not process an answer for your question at this time, please try again next time')
    }
}) */

//This function will handle getting the flashcard content which will be in json format
flash.addEventListener('click', async () => {
    const response = await fetch('/get-flashcards-content')
    let data = await response.json();
    if(data.success){
        alert('The flash card system is working')
        console.log(data.message)
    } else {
        alert('It did not work')
    }
})

flash.addEventListener('click', () => {
    window.location.href = '/flashcard';
})