const cityAliases = new Map(Object.entries({
  bangalore: "Bengaluru",
  gurgaon: "Gurugram",
  delhi: "New Delhi",
  "navi mumbai": "Mumbai",
}));

const query = document.querySelector("#query");
const cityFilter = document.querySelector("#city");
const status = document.querySelector("#status");
const results = document.querySelector("#jobs");

function normalizeCity(city) {
  const key = city.trim().toLowerCase();
  return cityAliases.get(key) ?? key.replace(/\b[a-z]/g, letter => letter.toUpperCase());
}

function prepareJobs(records) {
  const seen = new Set();
  const jobs = [];
  for (const job of records) {
    const city = normalizeCity(job.city);
    const key = JSON.stringify([job.company, job.title, city].map(value => value.trim().toLowerCase()));
    if (seen.has(key)) continue;
    seen.add(key);
    const years = job.experience.match(/\d+/g) ?? [];
    if (/fresher|intern/i.test(job.experience) || Math.min(...years.map(Number)) <= 1) {
      jobs.push({ ...job, city });
    }
  }
  return jobs.sort((a, b) => b.posted_on.localeCompare(a.posted_on));
}

function jobCard(job) {
  const card = document.createElement("article");
  const title = document.createElement("h2");
  title.textContent = job.title;
  const location = document.createElement("p");
  location.textContent = [job.company, job.city].join(" · ");
  const experience = document.createElement("p");
  experience.textContent = job.experience;
  const date = document.createElement("time");
  date.className = "date";
  date.dateTime = job.posted_on;
  date.textContent = job.posted_on;
  card.append(title, location, experience, date);
  return card;
}

async function init() {
  try {
    const response = await fetch("data/jobs.json");
    if (!response.ok) throw new Error("Could not fetch listings");
    const jobs = prepareJobs(await response.json());
    const cities = [...new Set(jobs.map(job => job.city))].sort();
    for (const city of cities) cityFilter.add(new Option(city, city));

    function render() {
      const term = query.value.trim().toLowerCase();
      const matches = jobs.filter(job =>
        (!cityFilter.value || job.city === cityFilter.value) &&
        job.title.toLowerCase().includes(term)
      );
      results.replaceChildren(...matches.map(jobCard));
      status.textContent = matches.length
        ? `${matches.length} ${matches.length === 1 ? "listing" : "listings"} · Newest first`
        : "No listings match your filters.";
    }

    query.addEventListener("input", render);
    cityFilter.addEventListener("change", render);
    render();
  } catch {
    status.textContent = "Could not load the job listings. Refresh to try again.";
  }
}

init();

