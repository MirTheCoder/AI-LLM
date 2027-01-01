let homeButton = document.getElementById('homeButton')
let askForm = document.getElementById('ask-form');
let overlay = document.getElementById('video-overlay')
let video = document.getElementById('video')
let title = document.getElementById('vid-title')
let section1 = document.getElementById('published-section')
let published = document.getElementById('published')
let section2 = document.getElementById('publisher-section')
let publisher = document.getElementById('publisher')
let section3 = document.getElementById('uploader-section')
let uploader = document.getElementById('uploader')
let description = document.getElementById('description')
let closeVid = document.getElementById('closePopup')
let buttonBox = document.getElementById('button-box')
let videoList = null;
let count = 0;

homeButton.addEventListener('click', ()=>{
    window.location.href = "/";
})

closeVid.addEventListener('click', () => {
    if(overlay.classList.contains('active')){
        overlay.classList.remove('active')
    }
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
        videoList = data.results;
        displayVideo(videoList)
    }


})

function displayVideo(vidList){
    //This will help format our date that we are receiving
    let date = new Date(vidList[0].published)
    let formatDate = date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: 'numeric',
      minute: '2-digit',
    });
    title.textContent = `Video Title: ${vidList[0].title}`
    published.textContent = `${formatDate}`
    publisher.textContent = `${vidList[0].publisher}`
    uploader.textContent = `${vidList[0].uploader}`
    description.textContent += vidList[0].description
    video.src = vidList[0].url
    overlay.classList.add('active')
}

function switchVids(){

}