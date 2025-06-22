import type { Actions, PageServerLoad } from './$types';
import { env } from '$env/dynamic/public';
import { fail, redirect } from '@sveltejs/kit';

type TicketSummary = {
	ticket_id: string;
	title: string;
	estimates: { user_name: string; option: number }[];
};

export const load: PageServerLoad = async ({ cookies }) => {
	const API_URL = env.PUBLIC_API_URL ?? 'http://localhost:3000';
	const secret = cookies.get('secret');
	const response = await fetch(`${API_URL}/ticket/estimates?secret=${secret}`);
	console.log(response);
	if (response.ok) {
		const data = await response.json();
		return {
			results: data.tickets as TicketSummary[]
		};
	} else {
		return {
			results: []
		};
	}
};

export const actions = {
	login: async ({ cookies, request, locals }) => {
		const API_URL = env.PUBLIC_API_URL ?? 'http://localhost:3000';
		const data = await request.formData();
		console.log(data.get('secret'));
		const secret = data.get('secret')?.toString();

		if (!secret) {
			return fail(400, {
				secret,
				error: 'No password provided!'
			});
		}

		const response = await fetch(`${API_URL}/login?secret=${secret}`, { method: 'POST' });
		console.log(response);
		if (response.ok) {
			cookies.set('secret', secret, { path: '/', maxAge: 5 * 60 }); // maxAge = 5min
			return { success: true };
		} else {
			cookies.delete('secret', { path: '/' });
			return fail(401, {
				error: 'Wrong password!'
			});
		}
	}
} satisfies Actions;
