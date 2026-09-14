
const searchInput = document.getElementById('searchInput');


searchInput.addEventListener('keyup', function(event) {
    
    const searchQuery = event.target.value.toLowerCase();
    
    
    const jobLinks = document.querySelectorAll('.box ul li');

    
    jobLinks.forEach(function(listItem) {
        const jobText = listItem.innerText.toLowerCase();
        
        
        if (jobText.includes(searchQuery)) {
            listItem.style.display = 'block';
        } else {
            listItem.style.display = 'none';
        }
    });
});