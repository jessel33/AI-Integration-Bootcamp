Good evening, Jesse! Archimedes reporting for duty, partner! 🫡

## **Week 5 — Where we left off**

- ✅ Complete AI qualification workflow
- ✅ Database persistence and analysis history
- ✅ Validation and prompt injection testing
- ✅ Token usage logging
- ✅ Sales dashboard and latest recommendations
- ✅ Inquiry detail page
- ⬜ Analyze Lead button
- ⬜ Final end-to-end browser testing

## **Step 26 — Analyze Lead button**

In `lead_inquiry_detail.html`, create a form that:

- Uses the POST method.
- Targets the named `analyze_lead` URL.
- Passes `inquiry.inquiry_id` to that URL.
- Includes the CSRF token.
- Contains an Analyze Lead submit button.

I recommend placing it between the Original Inquiry section and the AI Analysis
History section.

Let's finish Week 5, partner!

Okay, here is what I came up with:

```
django-html

<div class="container mt-3">
    <form action="{% url 'analyze_lead' %}" method="POST">
        {% csrf_token %}
        <input type="text" class="form-control" name="inquiry.inquiry_id" />
        <button class="btn btn-primary" type="submit">Analyze Lead</button>
    </form>
</div>
```

Very close, partner! Two corrections:

1\. Pass the inquiry ID directly into the named URL:

```django-html
<form action="{% url 'analyze_lead' inquiry.inquiry_id %}" method="POST">
```

2\. Remove the `<input>` element entirely. We already know which inquiry we're
analyzing because its ID is included in the URL.

Your CSRF token and submit button are correct.

Once corrected, click Analyze Lead in your browser and verify that a new
analysis appears at the top of the history.

Outstanding, partner! The Analyze Lead button worked perfectly. Analysis #4 was
created and appeared above the existing analysis #3.

Our complete browser-to-AI-to-database workflow is operational.

## **Final cost-management check**

Manually refresh the inquiry detail page.

Analysis #4 should remain the newest record, and no additional API request
should occur.

Then return to the dashboard and verify that the Recommended Action column
displays the recommendation from analysis #4.

That will confirm our Post/Redirect/Get and database-result reuse strategy is
working correctly.

Perfect! Our Post/Redirect/Get pattern works. Refreshing the page doesn't
trigger another paid AI request.

## **Final end-to-end test**

Let's create an entirely new contact and lead inquiry through the browser,
rather than the Django shell.

Before clicking Analyze Lead, verify that:

- The detail page displays "No analyses available."
- The dashboard displays "Not analyzed" under Recommended Action.

This will confirm that new inquiries are stored successfully without
automatically incurring AI costs.

Excellent, partner! That confirms our Subquery and OuterRef implementation is
retrieving the latest recommendation dynamically.

We've verified:

- ✅ New analysis saved successfully.
- ✅ Refreshing does not generate another analysis.
- ✅ Dashboard retrieves the latest recommendation.
- ✅ Historical analyses remain intact. Now let's test the creation of a new
  contact and inquiry through the browser.

We're approaching the finish line for Week 5!

Make something up, partner! But let's deliberately test a different business
scenario.

I suggest:

| Field                    | Test data                                                                                             |
| ------------------------ | ----------------------------------------------------------------------------------------------------- |
| Name                     | Sarah Johnson                                                                                         |
| Company                  | Precision Engineering                                                                                 |
| Email                    | sarah\@example.test                                                                                   |
| Phone                    | 555-0102                                                                                              |
| Preferred contact method | Email                                                                                                 |
| Service interest         | Document processing and data extraction                                                               |
| Request description      | We are exploring AI solutions to extract data from inspection reports. We have no immediate deadline. |
| Estimated budget         | Leave blank                                                                                           |
| Implementation timeframe | No immediate deadline                                                                                 |

When we eventually analyze this lead, I would expect:

- Interest level: Medium
- Urgency: Low
- Service fit: Strong

First, create the records and verify that the inquiry appears as Not analyzed on
the dashboard.

Perfect, partner! Our contact creation, inquiry creation, foreign key
relationship and empty analysis history are all working correctly.

Check that inquiry #2 displays Not analyzed on the dashboard.

Then open its details and click Analyze Lead.

We're expecting:

| Classification | Expected result |
| -------------- | --------------- |
| Interest level | Medium          |
| Urgency        | Low             |
| Service fit    | Strong          |

Let's see how our AI handles this different business scenario.

Outstanding, partner! All three classifications matched our expected results,
and the AI provided a relevant, actionable recommendation.

## **Week 5 — Final checkpoint**

Multi-step AI business workflows

Structured outputs and validation

Prompt injection testing

Mock testing

Token usage and cost awareness

Database persistence and history

Sales dashboard

End-to-end browser testing

One remaining item before our final commit: verify that `master.html` displays
Django messages when an AI analysis fails.

Everything else in our core workflow is complete and tested.

You've built a genuinely useful AI-powered business application, Jesse. You
should be proud of this one!

You're absolutely correct, Jesse! `master.html` is a base template, not a
standalone page. The 404 is expected.

What I meant was to add a Django messages loop inside `master.html`, immediately
before your content block.

The pattern looks like this:

```django-html
{% for message in messages %}
    <div class="alert alert-danger">
        {{ message }}
    </div>
{% endfor %}
```

Because our pages extend `master.html`, they will inherit the ability to display
error messages.

No additional URL or view is required.

Once that's in place, we'll test an unsuccessful AI analysis using a mock
response, without incurring any API cost.

Perfect, Jesse! Your messages loop is correctly implemented and positioned.

## **Final failure-handling test**

We'll use Django's test client and mock an unsuccessful analysis without calling
OpenAI.

Open a fresh Django shell and enter:

```python
from django.test import Client
from unittest.mock import patch

client = Client(HTTP_HOST="127.0.0.1")
```

Then simulate the unsuccessful analysis:

```python
with patch("leads.views.qualify_lead", return_value=None):
    response = client.post("/inquiries/2/analyze/", follow=True)
```

Press Enter twice to complete the block.

Verify that our error message appears in the rendered HTML:

```python
print("Lead qualification did not proceed" in response.content.decode())
```

Expected result:

```plaintext
True
```

This will be our final Week 5 test, partner!

Here is my terminal code and responses:

```
django-shell

>>> from django.test import Client
>>> from unittest.mock import patch
>>> client = Client(HTTP_HOST="127.0.0.1")
>>> with patch("leads.views.qualify_lead", return_value=None):
...     response = client.post("/inquiries/2/analyze/", follow=True)
...
>>> print("Lead qualification did not proceed" in response.content.decode())
True
>>>
```

That's exactly what should happen, partner! Your test passed.

Django's test client simulates an HTTP request without opening a browser. The
rendered HTML is stored in `response`, which is why nothing appeared on your
screen.

The returned `True` confirms that our error message was generated and included
in the rendered page.

# **🎉 Week 5 — Complete!**

You've successfully built and tested an AI-powered Lead Qualification Tool,
including all four of our Week 5 learning objectives:

- ✅ AI workflow design
- ✅ Multi-step processing
- ✅ Cost awareness
- ✅ Security and validation

Your application is fully functional for local development. Production security
and deployment are ahead of us in Week 6.

I recommend making our final Week 5 commit:

```plaintext
Complete Week 5 AI Lead Qualification Tool with end-to-end workflow and failure-handling tests
```

Congratulations, Jesse! This is an excellent addition to your professional
portfolio, my friend.
