package learning

import (
	"fmt"
	"slices"
	"testing"

	"aeropath/internal/domain"
)

// Questions of each topic of the CPL radio navigation paper, copied here from
// AMC1 ARA.FCL.300(b) so that a wrong table cannot validate itself.
var cplRadioNavigation = map[string]int{"01": 4, "02": 11, "03": 2, "06": 5}

func topicBank(license domain.License, subject string, category domain.Category, topics map[string]int, perTopic int) []*domain.Question {
	var bank []*domain.Question
	for topic := range topics {
		for i := 0; i < perTopic; i++ {
			bank = append(bank, &domain.Question{
				ID: fmt.Sprintf("%s-%s-%s-%d", license, subject, topic, i), LessonID: fmt.Sprintf("%s-%s-lesson%d", subject, topic, i%4),
				License: license, Category: category, Options: []string{"a", "b", "c", "d"},
				Tags: []string{"exam-mcq", "exam-subject:" + subject, "exam-topic:" + topic},
			})
		}
	}
	return bank
}

func topicOf(q *domain.Question) string {
	for _, tag := range q.Tags {
		if len(tag) > len("exam-topic:") && tag[:len("exam-topic:")] == "exam-topic:" {
			return tag[len("exam-topic:"):]
		}
	}
	return ""
}

func TestProfessionalPapersFollowTheOfficialTable(t *testing.T) {
	want := map[domain.License][][3]int{ // subject, questions, minutes
		domain.LicenseATPL: {{10, 44, 60}, {21, 80, 120}, {22, 60, 90}, {31, 25, 75}, {32, 45, 120}, {33, 42, 120}, {40, 48, 90}, {50, 84, 120}, {61, 55, 135}, {62, 66, 90}, {70, 42, 75}, {81, 46, 90}, {90, 34, 60}},
		domain.LicenseCPL:  {{10, 33, 45}, {21, 60, 90}, {22, 40, 60}, {31, 21, 60}, {32, 28, 75}, {33, 33, 90}, {40, 35, 60}, {50, 63, 90}, {61, 45, 120}, {62, 22, 30}, {70, 30, 60}, {81, 37, 75}, {90, 34, 60}},
		domain.LicenseIR:   {{10, 30, 45}, {22, 20, 30}, {33, 27, 75}, {40, 35, 60}, {50, 63, 90}, {62, 44, 60}, {90, 34, 60}},
	}
	for license, rows := range want {
		papers := Papers(license)
		if len(papers) != len(rows) {
			t.Fatalf("%s: %d papers, want %d", license, len(papers), len(rows))
		}
		for i, row := range rows {
			p := papers[i]
			if p.ID != fmt.Sprintf("%03d", row[0]) || p.Count != row[1] || p.Minutes != row[2] || p.TitleFr == "" || p.TitleEn == "" {
				t.Fatalf("%s: got %+v, want %v", license, p, row)
			}
		}
	}
	if len(Papers(domain.LicensePPL)) != 9 || len(Papers(domain.LicenseLAPL)) != 9 || len(Papers("unknown")) != 0 {
		t.Fatal("PPL and LAPL keep nine papers, an unknown licence has none")
	}
}

func TestProfessionalPaperDrawsEachTopicQuota(t *testing.T) {
	bank := topicBank(domain.LicenseCPL, "062", domain.CategoryNavigation, cplRadioNavigation, 40)
	// Same category, other subject; and same subject, other licence.
	bank = append(bank, topicBank(domain.LicenseCPL, "061", domain.CategoryNavigation, cplRadioNavigation, 40)...)
	bank = append(bank, topicBank(domain.LicenseATPL, "062", domain.CategoryNavigation, cplRadioNavigation, 40)...)
	paper, questions, err := NewEngine(pplQuestions{questions: bank}, nil).PracticeExam(domain.LicenseCPL, "062")
	if err != nil {
		t.Fatal(err)
	}
	if paper.ID != "062" || paper.Minutes != 30 || len(questions) != 22 {
		t.Fatalf("wrong paper: %+v with %d questions", paper, len(questions))
	}
	got, lessons, seen := map[string]int{}, map[string]int{}, map[string]bool{}
	for _, q := range questions {
		if q.License != domain.LicenseCPL || !slices.Contains(q.Tags, "exam-subject:062") || seen[q.ID] {
			t.Fatalf("question %s must not be here", q.ID)
		}
		seen[q.ID] = true
		got[topicOf(q)]++
		lessons[q.LessonID]++
	}
	for topic, count := range cplRadioNavigation {
		if got[topic] != count {
			t.Fatalf("topic %s: %d questions, want %d", topic, got[topic], count)
		}
	}
	for lesson, count := range lessons {
		if count > 3 { // 11 questions drawn over 4 lessons
			t.Fatalf("lesson %s gives %d questions", lesson, count)
		}
	}
}

func TestProfessionalPaperMixesItsTopics(t *testing.T) {
	engine := NewEngine(pplQuestions{questions: topicBank(domain.LicenseCPL, "062", domain.CategoryNavigation, cplRadioNavigation, 40)}, nil)
	for attempt := 0; attempt < 5; attempt++ {
		_, questions, err := engine.PracticeExam(domain.LicenseCPL, "062")
		if err != nil {
			t.Fatal(err)
		}
		changes := 0
		for i := 1; i < len(questions); i++ {
			if topicOf(questions[i]) != topicOf(questions[i-1]) {
				changes++
			}
		}
		if changes > len(cplRadioNavigation)-1 {
			return
		}
	}
	t.Fatal("questions stay grouped by topic: their order gives the topic away")
}

func TestProfessionalPaperFailsClosedWhenOneTopicIsShort(t *testing.T) {
	bank := topicBank(domain.LicenseCPL, "062", domain.CategoryNavigation, map[string]int{"01": 4, "02": 11, "06": 5}, 40)
	bank = append(bank, topicBank(domain.LicenseCPL, "062", domain.CategoryNavigation, map[string]int{"03": 2}, 1)...)
	if _, questions, err := NewEngine(pplQuestions{questions: bank}, nil).PracticeExam(domain.LicenseCPL, "062"); err == nil || len(questions) != 0 {
		t.Fatal("a paper with a missing topic must be refused, not filled with other topics")
	}
}

func TestInstrumentRatingHasNoGeneralNavigationPaper(t *testing.T) {
	bank := topicBank(domain.LicenseIR, "061", domain.CategoryNavigation, map[string]int{"01": 22, "02": 6, "03": 5, "04": 9, "05": 3}, 40)
	if _, _, err := NewEngine(pplQuestions{questions: bank}, nil).PracticeExam(domain.LicenseIR, "061"); err == nil {
		t.Fatal("061 is not an instrument rating subject")
	}
}
