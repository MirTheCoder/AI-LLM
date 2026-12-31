let homeButton = document.getElementById('homeButton')
let askForm = document.getElementById('ask-form');

homeButton.addEventListener('click', ()=>{
    window.location.href = "/";
})

//This will call our function for the search results
askForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    formData = new FormData(askForm)
    //Our way of sending the users question to our backend so that it can forward it to our AI for a response
    try{
        var response = await fetch('/get_videos', {
                    method: 'POST',
                    body: formData //We have to send the backend raw formData
        });
    } catch(e){
        alert('An error occurred while trying to search for the videos related to your prompt')
        //This will allow us to review any errors that come up through our console
        console.log('Error occurred while trying to obtain the teachable videos: ', e);
    }
    let data = await response.json();
    if(data.success){
        console.log(data.results) //So that we can see the results that the search received
    }

})