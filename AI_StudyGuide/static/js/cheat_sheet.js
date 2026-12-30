let home = document.getElementById('homeButton');
let askForm = document.getElementById('ask-form');
let pdfOverlay = document.getElementById('pdf-overlay');
let pdfFrame = document.getElementById('pdfFrame');
let closeButton = document.getElementById('closePopup');
let urlRoute = null;
let download = document.getElementById('downloadPdf');
let downloadBtn = document.getElementById('downloadSheet');


home.addEventListener('click', ()=> {
    window.location.href = "/";
})

downloadBtn.addEventListener('click', ()=> {
    download.click();
})

closeButton.addEventListener('click', ()=> {
    if(pdfOverlay.classList.contains('active')){
        pdfOverlay.classList.remove('active');
    }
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
    //This will allow us to create a temporary link that points our code to our pdf data so that it can be displayed on the screen
         let dataUrl = `data:application/pdf;base64,${data.bytes}`;
         let name = data.filename;
         const link = await fetch(dataUrl);
         let blob = await link.blob();
         if(urlRoute){
            URL.revokeObjectURL(currentPdfUrl); //Assures that we don't stock up pdf data within our cpu memory
         }
         urlRoute = URL.createObjectURL(blob);
         pdfFrame.src = urlRoute;
         download.href = urlRoute;
         download.download = name;
         //We then will display the pdf on the screen
            pdfOverlay.classList.add('active');
    } else {
        alert('We unfortunately can not make your cheat sheet at this time, please try again later')
    }
})