using System;

namespace SchoolScheduleApp.Core
{
    public static class AcademicWeekHelper
    {
        public static (DateTime Monday, DateTime Friday) GetCurrentWeekRange(DateTime? referenceDate = null)
        {
            var today = (referenceDate ?? DateTime.Today).Date;
            var diff = (7 + (today.DayOfWeek - DayOfWeek.Monday)) % 7;
            var monday = today.AddDays(-diff);
            var friday = monday.AddDays(4);
            return (monday, friday);
        }

        public static string GetCurrentWeekText(string prefix = "Неделя: ")
        {
            var (monday, friday) = GetCurrentWeekRange();
            return $"{prefix}{monday:dd.MM.yyyy} – {friday:dd.MM.yyyy}";
        }

        public static string GetCurrentWeekPeriodText()
        {
            var (monday, friday) = GetCurrentWeekRange();
            return $"{monday:dd.MM.yyyy} - {friday:dd.MM.yyyy}";
        }
    }
}
