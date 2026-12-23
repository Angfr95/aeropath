package learning

import (
	_ "embed"
	"encoding/json"

	"aeropath/internal/domain"
)

// professional_papers.json holds the official questions per syllabus topic and the time allowed
// for the ATPL(A), CPL(A) and IR(A) papers. The question bank tests read the same file.
//
//go:embed professional_papers.json
var professionalPapersJSON []byte

type professionalSubject struct {
	ID       string          `json:"id"`
	Category domain.Category `json:"category"`
	TitleFr  string          `json:"title_fr"`
	TitleEn  string          `json:"title_en"`
	Papers   map[domain.License]struct {
		Minutes int            `json:"minutes"`
		Topics  map[string]int `json:"topics"`
	} `json:"papers"`
}

var professionalSubjects = mustProfessionalSubjects()

func mustProfessionalSubjects() []professionalSubject {
	var table struct {
		Subjects []professionalSubject `json:"subjects"`
	}
	if err := json.Unmarshal(professionalPapersJSON, &table); err != nil {
		panic("professional_papers.json: " + err.Error())
	}
	return table.Subjects
}

func (s professionalSubject) paper(license domain.License) (ExamPaper, bool) {
	p, ok := s.Papers[license]
	if !ok {
		return ExamPaper{}, false
	}
	count := 0
	for _, n := range p.Topics {
		count += n
	}
	return ExamPaper{ID: s.ID, TitleFr: s.TitleFr, TitleEn: s.TitleEn, Count: count, Minutes: p.Minutes}, true
}

// professionalQuestions draws the official number of questions of each topic, then mixes the topics.
func (e *Engine) professionalQuestions(license domain.License, id string) ([]*domain.Question, error) {
	var result []*domain.Question
	for _, s := range professionalSubjects {
		if s.ID != id {
			continue
		}
		all, err := e.questionRepo.FindByLicenseAndCategory(license, s.Category)
		if err != nil {
			return nil, err
		}
		bank := eligible(all, license, "exam-subject:"+id)
		for topic, count := range s.Papers[license].Topics {
			drawn, err := spread(eligible(bank, license, "exam-topic:"+topic), count)
			if err != nil {
				return nil, err
			}
			result = append(result, drawn...)
		}
	}
	shuffle(result)
	return result, nil
}
