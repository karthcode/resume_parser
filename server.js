import express from "express";
import mongoose from "mongoose";
import bodyParser from "body-parser";
import cors from "cors";

const app = express();
app.use(cors());
app.use(bodyParser.json());

// MongoDB connection
await mongoose.connect("mongodb://127.0.0.1:27017/resumes", {
  useNewUrlParser: true,
  useUnifiedTopology: true,
});

// Mongoose Schema
const ResumeSchema = new mongoose.Schema({
  parsed_resume: {
    name: String,
    email: String,
    phone: String,
    education: [
      {
        degree: String,
        field_of_study: String,
        institution: String,
        year_of_graduation: String,
        percentage: String,
        CGPA: String
      }
    ],
    experience: [
      {
        name: String,
        description: String,
        years: String,
        location: String,
        position: String,
        skills: String,
        achievements: String
      }
    ],
    skills: [String],
    projects: [
      {
        name: String,
        description: String,
        technologies: [String],
        link: String
      }
    ],
    awards: [
      {
        title: String,
        description: String,
        year: String
      }
    ],
    publications: [
      {
        title: String,
        description: String,
        link: String,
        year: String
      }
    ],
    volunteer_experience: [
      {
        organization: String,
        role: String,
        description: String,
        years: String
      }
    ],
    achievements: [
      {
        title: String,
        description: String,
        year: String
      }
    ],
    certifications: [{
        title:
        {
          type: String,
          required: false
        },
        
        issuing_organization: String,
        year: String,
        link: String

      }],

    hobbies: [String],
    languages: [String],
    summary: [String],
    keywords: [String]
  }
});

const Resume = mongoose.model("Resume", ResumeSchema);

// POST endpoint to store resume
app.post("/upload-resume", async (req, res) => {
  try {
    const resumeData = req.body;
    if (!resumeData || !resumeData.parsed_resume || !resumeData.parsed_resume.name) {
      return res.status(400).json({ error: "Empty or invalid resume data" });
    }

    const newResume = new Resume(resumeData);
    await newResume.save();
    res.status(200).json({ message: "Resume saved successfully!" });
  } catch (err) {
    console.error("Error saving resume:", err);
    res.status(500).json({ error: "Failed to save resume" });
  }
});

// Start Express server
const PORT = 5000;
app.listen(PORT, () => {
  console.log(`✅ Express server running at http://localhost:${PORT}`);
});
