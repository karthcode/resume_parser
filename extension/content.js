(async () => {
  const response = await fetch("http://localhost:8000/resume-data");
  const resumeData = await response.json();

  const map = {
    full_name: ["name", "full name"],
    email: ["email", "e-mail"],
    phone: ["phone", "mobile"],
    address: ["address", "location"],
    skills: ["skills"],
    education: ["education", "qualification"],
    certifications: ["certifications", "certs"],
    achievements: ["achievements"],
    hobbies: ["hobbies"],
    languages: ["languages"]
  };

  const fillField = (selector, value) => {
    document.querySelectorAll('input, textarea').forEach(input => {
      const label = input.labels?.[0]?.innerText?.toLowerCase() || input.placeholder?.toLowerCase() || "";
      Object.entries(map).forEach(([key, keywords]) => {
        if (keywords.some(k => label.includes(k)) && resumeData[key]) {
          if (Array.isArray(resumeData[key])) {
            input.value = resumeData[key].join("\n");
          } else {
            input.value = resumeData[key];
          }
        }
      });
    });
  };

  fillField();
})();
