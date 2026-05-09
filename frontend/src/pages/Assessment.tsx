import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import {
  Alert,
  Autocomplete,
  Box,
  Button,
  Chip,
  Container,
  FormControl,
  Grid,
  InputLabel,
  MenuItem,
  Select,
  TextField,
  Typography,
} from '@mui/material'
import ArrowForwardIcon from '@mui/icons-material/ArrowForward'
import ArrowBackIcon from '@mui/icons-material/ArrowBack'
import CheckIcon from '@mui/icons-material/Check'
import { getAllSkills } from '../api/client'
import { UserProfile } from '../types'

/* ─── data ─────────────────────────────────────────────── */

const STEPS = [
  { id: 1, label: 'About you' },
  { id: 2, label: 'Skills' },
  { id: 3, label: 'Interests' },
  { id: 4, label: 'Preferences' },
]

const SKILL_CATEGORIES: Record<string, string[]> = {
  'Programming & Tech':    ['Python', 'JavaScript', 'TypeScript', 'Java', 'C#', 'C++', 'SQL', 'HTML', 'CSS', 'React', 'Node.js', 'Docker', 'Kubernetes', 'Linux', 'AWS', 'Azure'],
  'Data & Analytics':     ['Machine Learning', 'Data Analysis', 'Statistics', 'TensorFlow', 'PyTorch', 'Excel', 'Tableau', 'Power BI', 'Apache Spark'],
  'Design & Creative':    ['Figma', 'Adobe Photoshop', 'Adobe Illustrator', 'UI/UX Design', 'Graphic Design', 'Video Editing', 'Photography'],
  'Business':             ['Project Management', 'Leadership', 'Strategy', 'Financial Analysis', 'Marketing', 'Sales', 'Agile/Scrum'],
  'Science & Research':   ['Research Methods', 'Laboratory Skills', 'Scientific Writing', 'Biology', 'Chemistry', 'Physics'],
  'People & Comms':       ['Communication', 'Public Speaking', 'Teaching', 'Counseling', 'Teamwork', 'Negotiation', 'Empathy'],
  'Engineering':          ['CAD', 'Mechanical Design', 'Electrical Engineering', 'Civil Engineering', 'Problem Solving', 'Mathematics'],
}

const INTERESTS = [
  { label: 'Technology & Innovation', emoji: '💻' },
  { label: 'Data & Analytics',        emoji: '📊' },
  { label: 'Design & Creativity',     emoji: '🎨' },
  { label: 'Science & Research',      emoji: '🔬' },
  { label: 'Business & Strategy',     emoji: '📈' },
  { label: 'Healthcare & Medicine',   emoji: '🏥' },
  { label: 'Education & Teaching',    emoji: '📚' },
  { label: 'Engineering & Building',  emoji: '⚙️' },
  { label: 'Arts & Entertainment',    emoji: '🎭' },
  { label: 'Social Impact',           emoji: '🤝' },
  { label: 'Law & Justice',           emoji: '⚖️' },
  { label: 'Environment',             emoji: '🌱' },
  { label: 'Finance & Investment',    emoji: '💰' },
  { label: 'Cybersecurity',           emoji: '🛡️' },
  { label: 'Gaming & Media',          emoji: '🎮' },
  { label: 'Human Resources',         emoji: '👥' },
]

const WORK_ENVS = [
  { value: 'office',  label: 'Office',   desc: 'Team-based, in person' },
  { value: 'remote',  label: 'Remote',   desc: 'Work from anywhere'    },
  { value: 'hybrid',  label: 'Hybrid',   desc: 'Best of both'          },
  { value: 'outdoor', label: 'On-site',  desc: 'Field / hands-on'      },
]

const CAREER_VALUES = [
  'Work-Life Balance', 'High Salary', 'Job Security', 'Career Progression',
  'Making a Difference', 'Creativity', 'Teamwork', 'Autonomy',
  'Continuous Learning', 'Leadership', 'Helping Others', 'Problem Solving',
]

const BLANK: UserProfile = {
  userId: `user_${Date.now()}`,
  name: '', skills: [], interests: [],
  educationLevel: '', studyField: '',
  workEnvironment: '', careerValues: [],
  preferredIndustries: [],
}

/* ─── step indicator ────────────────────────────────────── */

function StepDots({ active, total }: { active: number; total: number }) {
  return (
    <Box sx={{ display: 'flex', gap: 0.75 }}>
      {Array.from({ length: total }).map((_, i) => (
        <Box
          key={i}
          sx={{
            height: 4, borderRadius: 99,
            width: i === active ? 24 : i < active ? 16 : 16,
            bgcolor: i === active ? '#6366F1' : i < active ? '#22C55E' : '#E4E4E7',
            transition: 'all 0.25s',
          }}
        />
      ))}
    </Box>
  )
}

/* ─── main component ────────────────────────────────────── */

export default function Assessment() {
  const navigate = useNavigate()
  const [step, setStep] = useState(0)
  const [form, setForm] = useState<UserProfile>(BLANK)
  const [allSkills, setAllSkills] = useState<string[]>([])
  const [skillCat, setSkillCat] = useState('Programming & Tech')
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    getAllSkills().then((d) => setAllSkills(d.skills ?? [])).catch(() => {})
  }, [])

  const validate = (): boolean => {
    setError(null)
    if (step === 0 && !form.name.trim()) { setError('Please enter your name.'); return false }
    if (step === 0 && !form.educationLevel) { setError('Please select your education level.'); return false }
    if (step === 1 && form.skills.length < 2) { setError('Add at least 2 skills.'); return false }
    if (step === 2 && form.interests.length < 2) { setError('Select at least 2 interests.'); return false }
    return true
  }

  const next = () => { if (validate()) setStep((s) => s + 1) }
  const back = () => { setError(null); setStep((s) => s - 1) }
  const submit = () => {
    localStorage.setItem('userProfile', JSON.stringify(form))
    navigate('/recommendations', { state: { userProfile: form } })
  }

  const toggle = (field: 'interests' | 'careerValues', val: string) =>
    setForm((f) => ({
      ...f,
      [field]: f[field].includes(val) ? f[field].filter((v) => v !== val) : [...f[field], val],
    }))

  const addSkill = (sk: string) => {
    if (!form.skills.includes(sk))
      setForm((f) => ({ ...f, skills: [...f.skills, sk] }))
  }

  return (
    <Box sx={{ bgcolor: '#FAFAFA', minHeight: '100vh', pt: 10, pb: 8 }}>
      <Container maxWidth="sm">

        {/* Header */}
        <Box sx={{ mb: 6 }}>
          <StepDots active={step} total={STEPS.length} />
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-end', mt: 3 }}>
            <Box>
              <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 600, letterSpacing: 1, textTransform: 'uppercase', fontSize: '0.7rem' }}>
                Step {step + 1} of {STEPS.length}
              </Typography>
              <Typography variant="h4" sx={{ mt: 0.5 }}>
                {STEPS[step].label}
              </Typography>
            </Box>
            {step > 0 && (
              <Button size="small" startIcon={<ArrowBackIcon />} onClick={back}
                sx={{ color: '#71717A', '&:hover': { color: '#09090B' } }}>
                Back
              </Button>
            )}
          </Box>
        </Box>

        {error && (
          <Alert severity="error" sx={{ mb: 3, borderRadius: 2 }} onClose={() => setError(null)}>
            {error}
          </Alert>
        )}

        {/* ── Step 0: About you ─────────────────────── */}
        {step === 0 && (
          <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2.5 }}>
            <TextField fullWidth label="Full Name" value={form.name} placeholder="e.g. Alex Johnson"
              onChange={(e) => setForm({ ...form, name: e.target.value })} />
            <FormControl fullWidth>
              <InputLabel>Education Level</InputLabel>
              <Select value={form.educationLevel} label="Education Level"
                onChange={(e) => setForm({ ...form, educationLevel: e.target.value })}
                sx={{ borderRadius: 2, bgcolor: '#FAFAFA' }}>
                <MenuItem value="High School">High School / A-Levels</MenuItem>
                <MenuItem value="Foundation">Foundation Year</MenuItem>
                <MenuItem value="Bachelor's">Bachelor's Degree</MenuItem>
                <MenuItem value="Master's">Master's Degree</MenuItem>
                <MenuItem value="PhD">PhD / Doctorate</MenuItem>
              </Select>
            </FormControl>
            <TextField fullWidth label="Field of Study (optional)" value={form.studyField}
              placeholder="e.g. Computer Science, Business"
              onChange={(e) => setForm({ ...form, studyField: e.target.value })} />
          </Box>
        )}

        {/* ── Step 1: Skills ────────────────────────── */}
        {step === 1 && (
          <Box>
            <Autocomplete multiple freeSolo options={allSkills} value={form.skills}
              onChange={(_, v) => setForm({ ...form, skills: v })}
              renderTags={(v, gp) =>
                v.map((opt, i) => {
                  const { key, ...tagProps } = gp({ index: i })
                  return <Chip key={key} label={opt} {...tagProps} size="small"
                    sx={{ bgcolor: '#6366F115', border: '1px solid #6366F130', color: '#4338CA', fontWeight: 600, m: 0.25 }} />
                })
              }
              renderInput={(p) => <TextField {...p} label="Search or type skills" placeholder="Type and press Enter…" />}
              sx={{ mb: 4 }}
            />

            {/* category tabs */}
            <Typography variant="caption" sx={{ color: '#A1A1AA', fontWeight: 700, letterSpacing: 1.5, textTransform: 'uppercase', fontSize: '0.65rem', display: 'block', mb: 1.5 }}>
              Quick add
            </Typography>
            <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap', mb: 2 }}>
              {Object.keys(SKILL_CATEGORIES).map((cat) => (
                <Box
                  key={cat}
                  onClick={() => setSkillCat(cat)}
                  sx={{
                    px: 2, py: 0.75, borderRadius: 99, cursor: 'pointer', fontSize: '0.8rem', fontWeight: 600,
                    border: '1px solid', transition: 'all 0.15s',
                    borderColor: skillCat === cat ? '#6366F1' : '#E4E4E7',
                    bgcolor: skillCat === cat ? '#6366F1' : '#fff',
                    color: skillCat === cat ? '#fff' : '#52525B',
                    '&:hover': { borderColor: '#6366F1' },
                  }}
                >
                  {cat}
                </Box>
              ))}
            </Box>
            <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
              {SKILL_CATEGORIES[skillCat].map((sk) => {
                const sel = form.skills.includes(sk)
                return (
                  <Box
                    key={sk}
                    onClick={() => addSkill(sk)}
                    sx={{
                      display: 'flex', alignItems: 'center', gap: 0.75,
                      px: 1.75, py: 0.75, borderRadius: 99, cursor: 'pointer',
                      border: '1px solid', transition: 'all 0.15s', fontSize: '0.82rem', fontWeight: 500,
                      borderColor: sel ? '#22C55E' : '#E4E4E7',
                      bgcolor: sel ? '#22C55E10' : '#fff',
                      color: sel ? '#15803D' : '#3F3F46',
                      '&:hover': { borderColor: sel ? '#22C55E' : '#6366F1', color: sel ? '#15803D' : '#6366F1' },
                    }}
                  >
                    {sel && <CheckIcon sx={{ fontSize: 13 }} />}
                    {sk}
                  </Box>
                )
              })}
            </Box>

            {form.skills.length > 0 && (
              <Box sx={{ mt: 3, p: 2, bgcolor: '#6366F108', borderRadius: 2, border: '1px solid #6366F120' }}>
                <Typography variant="caption" sx={{ color: '#4338CA', fontWeight: 700 }}>
                  {form.skills.length} skill{form.skills.length > 1 ? 's' : ''} selected
                </Typography>
              </Box>
            )}
          </Box>
        )}

        {/* ── Step 2: Interests ─────────────────────── */}
        {step === 2 && (
          <Box>
            <Typography variant="body2" sx={{ color: '#71717A', mb: 3 }}>
              Select everything that genuinely interests you. Pick at least 2.
            </Typography>
            <Grid container spacing={1.25}>
              {INTERESTS.map(({ label, emoji }) => {
                const sel = form.interests.includes(label)
                return (
                  <Grid item xs={6} sm={4} key={label}>
                    <Box
                      onClick={() => toggle('interests', label)}
                      sx={{
                        p: 2, borderRadius: 2.5, border: '1px solid', cursor: 'pointer',
                        textAlign: 'center', userSelect: 'none', transition: 'all 0.15s',
                        borderColor: sel ? '#6366F1' : '#E4E4E7',
                        bgcolor: sel ? '#6366F108' : '#fff',
                        '&:hover': { borderColor: '#6366F1', bgcolor: '#6366F105' },
                      }}
                    >
                      <Typography sx={{ fontSize: '1.4rem', mb: 0.5 }}>{emoji}</Typography>
                      <Typography variant="caption" fontWeight={sel ? 700 : 500}
                        sx={{ fontSize: '0.72rem', color: sel ? '#4338CA' : '#3F3F46', lineHeight: 1.3, display: 'block' }}>
                        {label}
                      </Typography>
                    </Box>
                  </Grid>
                )
              })}
            </Grid>
            {form.interests.length > 0 && (
              <Box sx={{ mt: 3, p: 2, bgcolor: '#6366F108', borderRadius: 2, border: '1px solid #6366F120' }}>
                <Typography variant="caption" sx={{ color: '#4338CA', fontWeight: 700 }}>
                  {form.interests.length} interest{form.interests.length > 1 ? 's' : ''} selected
                </Typography>
              </Box>
            )}
          </Box>
        )}

        {/* ── Step 3: Preferences ───────────────────── */}
        {step === 3 && (
          <Box>
            <Typography variant="subtitle2" fontWeight={700} sx={{ mb: 1.5 }}>
              Work environment
            </Typography>
            <Grid container spacing={1.5} sx={{ mb: 4 }}>
              {WORK_ENVS.map(({ value, label, desc }) => {
                const sel = form.workEnvironment === value
                return (
                  <Grid item xs={6} key={value}>
                    <Box
                      onClick={() => setForm({ ...form, workEnvironment: value })}
                      sx={{
                        p: 2, borderRadius: 2.5, border: '1px solid', cursor: 'pointer', transition: 'all 0.15s',
                        borderColor: sel ? '#6366F1' : '#E4E4E7',
                        bgcolor: sel ? '#6366F108' : '#fff',
                        '&:hover': { borderColor: '#6366F1' },
                      }}
                    >
                      <Typography variant="body2" fontWeight={sel ? 700 : 600}
                        sx={{ color: sel ? '#4338CA' : '#09090B' }}>
                        {label}
                      </Typography>
                      <Typography variant="caption" sx={{ color: '#A1A1AA', fontSize: '0.72rem' }}>
                        {desc}
                      </Typography>
                    </Box>
                  </Grid>
                )
              })}
            </Grid>

            <Typography variant="subtitle2" fontWeight={700} sx={{ mb: 1.5 }}>
              Career values <Typography component="span" variant="caption" sx={{ color: '#A1A1AA', fontWeight: 400 }}>(optional)</Typography>
            </Typography>
            <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
              {CAREER_VALUES.map((v) => {
                const sel = form.careerValues.includes(v)
                return (
                  <Box
                    key={v}
                    onClick={() => toggle('careerValues', v)}
                    sx={{
                      px: 2, py: 0.75, borderRadius: 99, cursor: 'pointer', fontSize: '0.82rem', fontWeight: 500,
                      border: '1px solid', transition: 'all 0.15s',
                      borderColor: sel ? '#6366F1' : '#E4E4E7',
                      bgcolor: sel ? '#6366F1' : '#fff',
                      color: sel ? '#fff' : '#52525B',
                      '&:hover': { borderColor: '#6366F1' },
                    }}
                  >
                    {v}
                  </Box>
                )
              })}
            </Box>
          </Box>
        )}

        {/* Navigation */}
        <Box sx={{ mt: 6, display: 'flex', justifyContent: step < STEPS.length - 1 ? 'flex-end' : 'space-between', alignItems: 'center' }}>
          {step === STEPS.length - 1 && (
            <Typography variant="caption" sx={{ color: '#A1A1AA' }}>
              All done — click to see your matches.
            </Typography>
          )}
          {step < STEPS.length - 1 ? (
            <Button variant="contained" size="large" endIcon={<ArrowForwardIcon />} onClick={next}>
              Continue
            </Button>
          ) : (
            <Button variant="contained" size="large" endIcon={<ArrowForwardIcon />} onClick={submit}
              sx={{ background: 'linear-gradient(135deg, #22C55E, #16A34A)', '&:hover': { background: 'linear-gradient(135deg, #16A34A, #15803D)' } }}>
              Get My Recommendations
            </Button>
          )}
        </Box>

      </Container>
    </Box>
  )
}
