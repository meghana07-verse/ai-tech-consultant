
const emails = [
  ["Password help", "How do I change my password?"],
  ["Connect domain", "How do I connect a domain?"],
  ["Staff account", "How do I add a staff account?"],
  ["Homepage", "How do I change the homepage?"],
  ["Payment method", "How do I add a payment method?"],
  ["Refund request", "Please refund my last payment."],
  ["Subscription cancellation", "Cancel my subscription."],
  ["Duplicate charge", "I was charged twice."],
  ["Complaint", "I am unhappy with your service."],
  ["Delayed support", "Your support team has not replied."],
  ["Redesign quote", "Can I get a quote for a redesign?"],
  ["Custom work price", "What is the price for custom work?"],
  ["Schedule call", "Can we schedule a call?"],
  ["Move meeting", "I need to move our meeting."],
  ["Website error", "The site is showing an error."],
  ["Image upload", "Images are not uploading."],
  ["Domain issue", "My domain is not resolving."],
  ["Invoice copy", "I need an invoice copy."],
  ["Ticket follow-up", "Can you follow up on ticket 123?"],
  ["New feature", "I want to add a new feature."],
  ["Delete account", "Please delete my account."],
  ["Login problem", "I cannot log in."]
];

let passed = 0;
let failed = 0;

for (const [subject, body] of emails) {
  try {
    const response = await fetch("http://127.0.0.1:3000/draft", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ subject, body })
    });

    const result = await response.json();

    if (
      response.ok &&
      result.draft &&
      result.requiresHumanApproval === true
    ) {
      passed++;
      console.log(`PASS: ${subject}`);
    } else {
      failed++;
      console.log(`FAIL: ${subject}`, result);
    }
  } catch (error) {
    failed++;
    console.log(`ERROR: ${subject}`, error.message);
  }
}

console.log("\nTask 2 Test Summary");
console.log(`Passed: ${passed}`);
console.log(`Failed: ${failed}`);
console.log(`Total: ${emails.length}`);
