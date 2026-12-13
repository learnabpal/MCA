#include <iostream>
#include <string>

using namespace std;

struct Node
{
      int coef, expo;
      Node *next;
};

Node *insert_begin(Node *head, int c, int e)
{
      Node *nn = new Node;
      nn->coef = c;
      nn->expo = e;
      nn->next = head;
      return nn;
}

Node *reverse(Node *head)
{
      Node *prev = nullptr;
      Node *curr = head;

      while (curr != nullptr)
      {
            Node *temp = curr->next;
            curr->next = prev;
            prev = curr;
            curr = temp;
      }

      return prev;
}

void display(Node *head)
{
      if (head == nullptr)
      {
            cout << "0" << endl;
            return;
      }

      bool first = true;

      while (head != nullptr)
      {
            if (head->coef != 0)
            {
                  if (!first)
                        cout << (head->coef > 0 ? " + " : " - ");
                  else if (head->coef < 0)
                        cout << "-";

                  int c = abs(head->coef);

                  if (head->expo == 0)
                        cout << c;
                  else
                  {
                        if (c != 1)
                              cout << c;

                        cout << "x";

                        if (head->expo != 1)
                              cout << "^" << head->expo;
                  }

                  first = false;
            }

            head = head->next;
      }

      if (first)
            cout << "0";

      cout << endl;
}

Node *add(Node *p1, Node *p2)
{
      Node *result = nullptr;

      while (p1 != nullptr && p2 != nullptr)
      {
            if (p1->expo == p2->expo)
            {
                  result = insert_begin(result, p1->coef + p2->coef, p1->expo);
                  p1 = p1->next;
                  p2 = p2->next;
            }
            else if (p1->expo > p2->expo)
            {
                  result = insert_begin(result, p1->coef, p1->expo);
                  p1 = p1->next;
            }
            else
            {
                  result = insert_begin(result, p2->coef, p2->expo);
                  p2 = p2->next;
            }
      }

      while (p1 != nullptr)
      {
            result = insert_begin(result, p1->coef, p1->expo);
            p1 = p1->next;
      }

      while (p2 != nullptr)
      {
            result = insert_begin(result, p2->coef, p2->expo);
            p2 = p2->next;
      }

      return result;
}

Node *subtract(Node *p1, Node *p2)
{
      Node *result = nullptr;

      while (p1 != nullptr && p2 != nullptr)
      {
            if (p1->expo == p2->expo)
            {
                  result = insert_begin(result, p1->coef - p2->coef, p1->expo);
                  p1 = p1->next;
                  p2 = p2->next;
            }
            else if (p1->expo > p2->expo)
            {
                  result = insert_begin(result, p1->coef, p1->expo);
                  p1 = p1->next;
            }
            else
            {
                  result = insert_begin(result, -p2->coef, p2->expo);
                  p2 = p2->next;
            }
      }

      while (p1 != nullptr)
      {
            result = insert_begin(result, p1->coef, p1->expo);
            p1 = p1->next;
      }

      while (p2 != nullptr)
      {
            result = insert_begin(result, -p2->coef, p2->expo);
            p2 = p2->next;
      }

      return result;
}

void do_polynomial()
{
      Node *p1 = nullptr;
      Node *p2 = nullptr;
      int n, c;

      cout << "Enter degree of polynomials: ";
      cin >> n;

      for (int t = 1; t <= 2; t++)
      {
            cout << "Enter coefficients of polynomial " << t << " (from x^0 to x^" << n << "):\n";
            for (int i = 0; i <= n; i++)
            {
                  cin >> c;
                  if (t == 1)
                        p1 = insert_begin(p1, c, i);
                  if (t == 2)
                        p2 = insert_begin(p2, c, i);
            }
      }

      cout << "\nFirst polynomial: ";
      display(p1);

      cout << "Second polynomial: ";
      display(p2);

      Node *sum = add(p1, p2);
      sum = reverse(sum);
      cout << "Addition: ";
      display(sum);

      Node *diff = subtract(p1, p2);
      diff = reverse(diff);
      cout << "Subtraction: ";
      display(diff);
}

int main()
{
      do_polynomial();
      return 0;
}