#include <iostream>
#include <string>

using namespace std;

struct Node
{
      int digit;
      Node *next;
};

Node *insert_begin(Node *head, int d)
{
      Node *temp = new Node;
      temp->digit = d;
      temp->next = head;
      return temp;
}

Node *create_list(string num)
{
      Node *head = nullptr;
      for (int i = 0; i < num.length(); i++)
      {
            int d = num[i] - '0';
            head = insert_begin(head, d);
      }
      return head;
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
            return;

      display(head->next);
      cout << head->digit;
}

Node *add(Node *n1, Node *n2)
{
      Node *result = nullptr;
      int carry = 0;

      while (n1 != nullptr || n2 != nullptr || carry != 0)
      {
            int sum = carry;

            if (n1 != nullptr)
            {
                  sum += n1->digit;
                  n1 = n1->next;
            }

            if (n2 != nullptr)
            {
                  sum += n2->digit;
                  n2 = n2->next;
            }

            result = insert_begin(result, sum % 10);
            carry = sum / 10;
      }

      return result;
}

Node *subtract(Node *n1, Node *n2)
{
      Node *result = nullptr;
      int borrow = 0;

      while (n1 != nullptr)
      {
            int diff = n1->digit - borrow;

            if (n2 != nullptr)
            {
                  diff -= n2->digit;
                  n2 = n2->next;
            }

            if (diff < 0)
            {
                  diff += 10;
                  borrow = 1;
            }
            else
            {
                  borrow = 0;
            }

            result = insert_begin(result, diff);
            n1 = n1->next;
      }

      Node *last_nonzero = nullptr;
      Node *curr = result;

      while (curr != nullptr)
      {
            if (curr->digit != 0)
                  last_nonzero = curr;

            curr = curr->next;
      }

      if (last_nonzero != nullptr)
      {
            Node *temp = last_nonzero->next;
            last_nonzero->next = nullptr;

            while (temp != nullptr)
            {
                  Node *next = temp->next;
                  delete temp;
                  temp = next;
            }
      }
      else if (result != nullptr)
      {
            Node *temp = result->next;
            result->next = nullptr;

            while (temp != nullptr)
            {
                  Node *next = temp->next;
                  delete temp;
                  temp = next;
            }
      }

      return result;
}

void do_calculation()
{
      string num1, num2;

      cout << "Enter first number: ";
      cin >> num1;

      cout << "Enter second number: ";
      cin >> num2;

      Node *n1 = create_list(num1);
      Node *n2 = create_list(num2);

      cout << "\nFirst number: ";
      display(n1);

      cout << "\nSecond number: ";
      display(n2);

      Node *sum = add(n1, n2);
      cout << "\n\nAddition: ";
      display(reverse(sum));

      Node *diff = subtract(n1, n2);
      cout << "\nSubtraction: ";
      display(reverse(diff));

      cout << endl;
}

int main()
{
      do_calculation();
      return 0;
}