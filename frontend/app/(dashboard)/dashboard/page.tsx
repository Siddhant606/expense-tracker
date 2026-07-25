import StatCard from "@/components/common/StatCard";
import {
  Wallet,
  ArrowDownCircle,
  ArrowUpCircle,
  PiggyBank,
} from "lucide-react";

export default function DashboardPage() {
  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-4xl font-bold tracking-tight">
          Dashboard
        </h1>

        <p className="text-muted-foreground">
          Welcome back!
        </p>
      </div>

      <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">
        <StatCard
          title="Total Balance"
          value="₹1,25,000"
          description="Available balance"
          icon={Wallet}
        />

        <StatCard
          title="Income"
          value="₹75,000"
          description="This month"
          icon={ArrowDownCircle}
        />

        <StatCard
          title="Expenses"
          value="₹28,500"
          description="This month"
          icon={ArrowUpCircle}
        />

        <StatCard
          title="Savings"
          value="₹46,500"
          description="Current month"
          icon={PiggyBank}
        />
      </div>
    </div>
  );
}