let home = document.getElementById('homeButton');
let askForm = document.getElementById('ask-form');

home.addEventListener('click', ()=> {
    window.location.href = "/";
})

askForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    formData = new FormData(askForm)
    //Calling our backend to help us make the cheat sheet
    const response = await fetch('/cheat-sheet-material', {
                    method: 'POST',
                    body: formData //We have to send the backend raw formData
    });

    let data = await response.json();
    if(data.success){
        console.log(data.message)

    } else {
        alert('We unfortunately can not make your cheat sheet at this time, please try again later')
    }
})