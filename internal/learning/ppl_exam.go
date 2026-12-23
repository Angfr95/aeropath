package learning

import (
	"fmt"
	"math/rand"
	"slices"

	"aeropath/internal/domain"
)

// ExamPaper is one theory paper of a licence: its subject, number of questions and time allowed.
// These are practice papers, not official questions or a licence recommendation.
type ExamPaper struct {
	ID      string `json:"id"`
	TitleFr string `json:"title_fr"`
	TitleEn string `json:"title_en"`
	Count   int    `json:"count"`
	Minutes int    `json:"minutes"`
}

// PPLPapers is the French PPL(A) and LAPL(A) format, DSAC notice of 3 October 2023, effective 4 December 2023.
var PPLPapers = []ExamPaper{
	{"airlaw", "Droit aérien", "Air law", 20, 30},
	{"human_performance", "Performance humaine", "Human performance", 12, 18},
	{"meteorology", "Météorologie", "Meteorology", 20, 30},
	{"communications", "Communications", "Communications", 8, 12},
	{"navigation", "Navigation", "Navigation", 20, 50},
	{"principles_of_flight", "Principes du vol", "Principles of flight", 12, 18},
	{"operational_procedures", "Procédures opérationnelles", "Operational procedures", 12, 18},
	{"flight_performance_planning", "Performances et préparation du vol", "Flight performance and planning", 12, 18},
	{"aircraft_general", "Connaissance générale de l’aéronef", "Aircraft general knowledge", 12, 18},
}

// Papers lists the theory papers of a licence, in the official order; none for an unknown licence.
func Papers(license domain.License) []ExamPaper {
	switch license {
	case domain.LicensePPL, domain.LicenseLAPL:
		return PPLPapers
	}
	papers := make([]ExamPaper, 0, len(professionalSubjects))
	for _, s := range professionalSubjects {
		if p, ok := s.paper(license); ok {
			papers = append(papers, p)
		}
	}
	return papers
}

// PracticeExam draws one paper of a licence, or refuses when the bank cannot fill it.
// Eligibility is explicit: four options alone do not qualify imported content.
func (e *Engine) PracticeExam(license domain.License, id string) (ExamPaper, []*domain.Question, error) {
	papers := Papers(license)
	i := slices.IndexFunc(papers, func(p ExamPaper) bool { return p.ID == id })
	if i < 0 {
		return ExamPaper{}, nil, fmt.Errorf("aucune épreuve %s pour la licence %s", id, license)
	}
	paper := papers[i]
	if license == domain.LicensePPL || license == domain.LicenseLAPL {
		all, err := e.questionRepo.FindByLicense(license)
		if err != nil {
			return paper, nil, err
		}
		result, err := spread(eligible(all, license, "exam-subject:"+id), paper.Count)
		return paper, result, err
	}
	result, err := e.professionalQuestions(license, id)
	return paper, result, err
}

// eligible keeps the four-option exam questions of a licence that carry a tag, each once.
func eligible(all []*domain.Question, license domain.License, tag string) []*domain.Question {
	var kept []*domain.Question
	seen := map[string]bool{}
	for _, q := range all {
		if q == nil || seen[q.ID] || q.License != license || len(q.Options) != 4 ||
			!slices.Contains(q.Tags, "exam-mcq") || !slices.Contains(q.Tags, tag) {
			continue
		}
		seen[q.ID] = true
		kept = append(kept, q)
	}
	return kept
}

// spread draws count questions, one lesson after the other in random order,
// so that a large lesson cannot dominate a paper.
func spread(questions []*domain.Question, count int) ([]*domain.Question, error) {
	if len(questions) < count {
		return nil, fmt.Errorf("banque insuffisante pour cette épreuve")
	}
	groups := map[string][]*domain.Question{}
	for _, q := range questions {
		groups[q.LessonID] = append(groups[q.LessonID], q)
	}
	keys := make([]string, 0, len(groups))
	for key, group := range groups {
		keys = append(keys, key)
		shuffle(group)
	}
	rand.Shuffle(len(keys), func(i, j int) { keys[i], keys[j] = keys[j], keys[i] })
	result := make([]*domain.Question, 0, count)
	for round := 0; ; round++ {
		for _, key := range keys {
			if len(result) == count {
				return result, nil
			}
			if round < len(groups[key]) {
				result = append(result, groups[key][round])
			}
		}
	}
}

func shuffle(questions []*domain.Question) {
	rand.Shuffle(len(questions), func(i, j int) { questions[i], questions[j] = questions[j], questions[i] })
}
