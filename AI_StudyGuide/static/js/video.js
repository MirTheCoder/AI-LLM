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
let leftClick = document.getElementById('left')
let rightClick = document.getElementById('right')
let vidCount = document.getElementById('vidCount')
let videoList = null;
let count = 0;

homeButton.addEventListener('click', ()=>{
    window.location.href = "/";
})

closeVid.addEventListener('click', () => {
    if(overlay.classList.contains('active')){
        overlay.classList.remove('active')
    }
    video.src = ""; //This will ensure that the video does not keep playing even after the user closes out of the video popup
})

rightClick.addEventListener('click', (e) => {
    switchVids(e);
})

leftClick.addEventListener('click', (e) => {
    switchVids(e);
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
    let date = formatDate(videoList[count].published)
    title.textContent = `Video Title: ${vidList[count].title}`
    published.textContent = `${date}`
    publisher.textContent = `${vidList[count].publisher}`
    uploader.textContent = `${vidList[count].uploader}`
    description.textContent += vidList[count].description
    video.src = vidList[count].url
    vidCount.textContent = `${count + 1}/${vidList.length}` //This will allow users to see what video they are on and how many videos there are in total
    overlay.classList.add('active')
}

//This function will handle the formatting of the publishing date of the video
function formatDate(date){
    let day = new Date(date)
    let formatDate = day.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: 'numeric',
      minute: '2-digit',
    });
    return formatDate
}

// This function will handle the switching from video to video
function switchVids(e){
    let suspect = e.target.id
    if(suspect == "right"){
        //Adding a safety check to make sure that the user does not go too far right
        if((count + 1) <= (videoList.length - 1)){
            count++;
            vidCount.textContent = `${count + 1}/${videoList.length}`
            let date = formatDate(videoList[count].published)
            title.textContent = `Video Title: ${videoList[count].title}`
            published.textContent = `${date}`
            publisher.textContent = `${videoList[count].publisher}`
            uploader.textContent = `${videoList[count].uploader}`
            description.textContent = "Description: " //This will assure that we don't have multiple descriptions at one time
            description.textContent += videoList[count].description
            video.src = videoList[count].url
        }
    } else {
         if((count - 1) >= 0){
            count--;
            vidCount.textContent = `${count + 1}/${videoList.length}`
            let date = formatDate(videoList[count].published)
            title.textContent = `Video Title: ${videoList[count].title}`
            published.textContent = `${date}`
            publisher.textContent = `${videoList[count].publisher}`
            uploader.textContent = `${videoList[count].uploader}`
            description.textContent = "Description: " //This will assure that we don't have multiple descriptions at one time
            description.textContent += videoList[count].description
            video.src = videoList[count].url
        }
    }
}