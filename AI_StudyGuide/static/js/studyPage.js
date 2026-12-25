let answerBox = document.getElementById('answer-box');
let askForm = document.getElementById('ask-form');

//We are adding a listener here that will allow us to obtain the users questions
askForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    answerBox.innerHTML = ''; //For our testing phase, we wanna make sure that we clear our answer box every time we submit a new question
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
    } else {
        alert('We unfortunately can not process an answer for your question at this time, please try again next time')
    }
})